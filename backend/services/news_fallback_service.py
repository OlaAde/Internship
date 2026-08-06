"""Fallback news headlines + VADER scores when Alpha Vantage is rate-limited."""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
import json
import os

import pandas as pd
import requests
from dotenv import load_dotenv
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
CACHE_DIR = RAW_DIR / "headline_cache"

TICKER_QUERIES = {
    "AAPL": "Apple OR AAPL",
    "MSFT": "Microsoft OR MSFT",
    "NVDA": "NVIDIA OR NVDA",
    "AMZN": "Amazon OR AMZN",
    "GOOGL": "Google OR Alphabet OR GOOGL",
    "META": "Meta Platforms OR Facebook OR META",
    "TSLA": "Tesla OR TSLA",
    "JPM": "JPMorgan OR JPM",
    "V": "Visa Inc OR NYSE:V",
    "XOM": "Exxon OR XOM",
}


def _label_from_score(score: float) -> str:
    if score > 0.05:
        return "Bullish"
    if score < -0.05:
        return "Bearish"
    return "Neutral"


def _cache_path(ticker: str) -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    return CACHE_DIR / f"{ticker.upper()}.json"


def save_ticker_cache(ticker: str, payload: dict) -> None:
    path = _cache_path(ticker)
    path.write_text(
        json.dumps(
            {
                "ticker": ticker.upper(),
                "label": payload.get("label", "Neutral"),
                "aggregate_score": payload.get("aggregate_score", 0.0),
                "headlines": payload.get("headlines", []),
                "days": payload.get("days", []),
            },
            indent=2,
        )
    )


def load_ticker_cache(ticker: str) -> dict | None:
    path = _cache_path(ticker)
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text())
        if data.get("headlines"):
            return data
    except (json.JSONDecodeError, OSError):
        return None
    return None


def _from_apple_csv(limit: int = 10) -> dict | None:
    csv_path = RAW_DIR / "apple_news_data.csv"
    if not csv_path.exists():
        return None
    df = pd.read_csv(
        csv_path,
        usecols=["date", "title", "link", "sentiment_polarity"],
    )
    df["date"] = pd.to_datetime(df["date"], utc=True, errors="coerce")
    df = df.dropna(subset=["date", "title"]).sort_values("date", ascending=False)
    latest = df.head(limit)
    if latest.empty:
        return None
    scores = pd.to_numeric(latest["sentiment_polarity"], errors="coerce").fillna(0)
    aggregate = float(scores.mean()) if len(scores) else 0.0
    headlines = [
        {
            "title": row.title,
            "url": row.link if isinstance(row.link, str) else "",
            "source": "",
            "publishedAt": pd.to_datetime(row.date)
            .tz_convert(None)
            .strftime("%Y-%m-%d %H:%M"),
            "score": round(float(row.sentiment_polarity or 0), 4),
        }
        for row in latest.itertuples()
    ]
    return {
        "label": _label_from_score(aggregate),
        "aggregate_score": round(aggregate, 4),
        "headlines": headlines,
        "days": [],
    }


def fetch_newsapi_headlines(ticker: str, days: int = 7, limit: int = 10) -> dict | None:
    load_dotenv()
    api_key = os.getenv("NEWS_API_KEY")
    if not api_key:
        return None

    query = TICKER_QUERIES.get(ticker.upper(), ticker.upper())
    end = date.today()
    start = end - timedelta(days=max(1, days))
    analyzer = SentimentIntensityAnalyzer()

    response = requests.get(
        "https://newsapi.org/v2/everything",
        params={
            "q": query,
            "language": "en",
            "sortBy": "publishedAt",
            "from": start.isoformat(),
            "to": end.isoformat(),
            "pageSize": min(max(limit * 3, 20), 100),
            "page": 1,
            "apiKey": api_key,
        },
        timeout=20,
    )
    if response.status_code >= 400:
        return None
    payload = response.json()
    if payload.get("status") != "ok":
        return None

    headlines = []
    scores = []
    for article in payload.get("articles") or []:
        title = (article.get("title") or "").strip()
        if not title or title.lower() == "[removed]":
            continue
        description = article.get("description") or ""
        text = f"{title} {description}".strip()
        score = float(analyzer.polarity_scores(text)["compound"])
        published = pd.to_datetime(
            article.get("publishedAt"),
            errors="coerce",
            utc=True,
        )
        published_at = (
            published.tz_convert(None).strftime("%Y-%m-%d %H:%M")
            if not pd.isna(published)
            else ""
        )
        source = ""
        src = article.get("source")
        if isinstance(src, dict):
            source = src.get("name") or ""
        headlines.append(
            {
                "title": title,
                "url": article.get("url") or "",
                "source": source,
                "publishedAt": published_at,
                "score": round(score, 4),
            }
        )
        scores.append(score)
        if len(headlines) >= limit:
            break

    if not headlines:
        return None

    aggregate = float(sum(scores) / len(scores))
    return {
        "label": _label_from_score(aggregate),
        "aggregate_score": round(aggregate, 4),
        "headlines": headlines,
        "days": [],
    }


def fetch_yfinance_headlines(ticker: str, limit: int = 10) -> dict | None:
    try:
        import yfinance as yf
    except ImportError:
        return None

    analyzer = SentimentIntensityAnalyzer()
    try:
        items = yf.Ticker(ticker).news or []
    except Exception:
        return None

    headlines = []
    scores = []
    for item in items:
        content = item.get("content") if isinstance(item, dict) else None
        if isinstance(content, dict):
            title = (content.get("title") or "").strip()
            summary = content.get("summary") or ""
            url = ""
            link = content.get("clickThroughUrl") or content.get("canonicalUrl") or {}
            if isinstance(link, dict):
                url = link.get("url") or ""
            provider = content.get("provider") or {}
            source = provider.get("displayName") or "" if isinstance(provider, dict) else ""
            published_raw = content.get("pubDate") or content.get("displayTime")
        else:
            title = (item.get("title") or "").strip()
            summary = item.get("summary") or item.get("publisher") or ""
            url = item.get("link") or ""
            source = item.get("publisher") or ""
            published_raw = item.get("providerPublishTime")

        if not title:
            continue
        score = float(analyzer.polarity_scores(f"{title} {summary}".strip())["compound"])
        published_at = ""
        if published_raw is not None:
            try:
                if isinstance(published_raw, (int, float)):
                    published_at = pd.to_datetime(published_raw, unit="s").strftime(
                        "%Y-%m-%d %H:%M"
                    )
                else:
                    published_at = pd.to_datetime(published_raw).strftime("%Y-%m-%d %H:%M")
            except Exception:
                published_at = str(published_raw)

        headlines.append(
            {
                "title": title,
                "url": url,
                "source": source,
                "publishedAt": published_at,
                "score": round(score, 4),
            }
        )
        scores.append(score)
        if len(headlines) >= limit:
            break

    if not headlines:
        return None

    aggregate = float(sum(scores) / len(scores))
    return {
        "label": _label_from_score(aggregate),
        "aggregate_score": round(aggregate, 4),
        "headlines": headlines,
        "days": [],
    }


def resolve_fallback_news(ticker: str, days: int = 7, limit: int = 10) -> dict | None:
    """
    Best-effort headlines for any watchlist ticker when Alpha is unavailable.
    Prefer live NewsAPI/yfinance, then per-ticker cache, then AAPL CSV only for AAPL.
    """
    ticker = ticker.upper().strip()

    for fetcher in (
        lambda: fetch_newsapi_headlines(ticker, days=days, limit=limit),
        lambda: fetch_yfinance_headlines(ticker, limit=limit),
    ):
        try:
            payload = fetcher()
        except Exception:
            payload = None
        if payload and payload.get("headlines"):
            try:
                save_ticker_cache(ticker, payload)
            except OSError:
                pass
            return payload

    cached = load_ticker_cache(ticker)
    if cached:
        return cached

    if ticker == "AAPL":
        return _from_apple_csv(limit=limit)
    return None
