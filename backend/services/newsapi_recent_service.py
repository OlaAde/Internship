"""Lightweight recent NewsAPI pull (VADER only) for training injection."""

from __future__ import annotations

from datetime import date, timedelta
import os

import pandas as pd
import requests
from dotenv import load_dotenv
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def fetch_newsapi_daily(
    query: str = "Apple OR AAPL",
    days: int = 30,
) -> pd.DataFrame:
    """
    Fetch recent headlines from NewsAPI /everything and aggregate daily
    VADER sentiment. Free developer keys typically allow ~1 month of history.
    """
    load_dotenv()
    api_key = os.getenv("NEWS_API_KEY")
    if not api_key:
        raise RuntimeError("NEWS_API_KEY missing in backend/.env")

    end = date.today()
    start = end - timedelta(days=days)
    session = requests.Session()
    analyzer = SentimentIntensityAnalyzer()

    all_articles = []
    for page in range(1, 6):  # cap pages to stay within free-tier limits
        params = {
            "q": query,
            "language": "en",
            "sortBy": "publishedAt",
            "from": start.isoformat(),
            "to": end.isoformat(),
            "pageSize": 100,
            "page": page,
            "apiKey": api_key,
        }
        response = session.get(
            "https://newsapi.org/v2/everything",
            params=params,
            timeout=20,
        )
        if response.status_code == 426:
            break
        response.raise_for_status()
        payload = response.json()
        if payload.get("status") != "ok":
            raise RuntimeError(payload.get("message", "NewsAPI error"))
        articles = payload.get("articles") or []
        if not articles:
            break
        all_articles.extend(articles)
        if len(articles) < 100:
            break

    if not all_articles:
        return pd.DataFrame(
            columns=[
                "date",
                "avg_sentiment_vader",
                "avg_sentiment_FinBert",
                "sentiment_std",
                "positive_ratio",
                "negative_ratio",
                "article_count",
            ]
        )

    rows = []
    for article in all_articles:
        title = article.get("title") or ""
        description = article.get("description") or ""
        text = f"{title} {description}".strip()
        if not text:
            continue
        published = pd.to_datetime(
            article.get("publishedAt"),
            errors="coerce",
            utc=True,
        )
        if pd.isna(published):
            continue
        score = float(analyzer.polarity_scores(text)["compound"])
        rows.append(
            {
                "date": published.tz_convert(None).normalize(),
                "score": score,
                "title": title,
            }
        )

    df = pd.DataFrame(rows)
    if df.empty:
        return df

    df["positive"] = df["score"] > 0.05
    df["negative"] = df["score"] < -0.05
    daily = (
        df.groupby("date", as_index=False)
        .agg(
            avg_sentiment_vader=("score", "mean"),
            avg_sentiment_FinBert=("score", "mean"),
            sentiment_std=("score", "std"),
            positive_ratio=("positive", "mean"),
            negative_ratio=("negative", "mean"),
            article_count=("title", "count"),
        )
    )
    daily["sentiment_std"] = daily["sentiment_std"].fillna(0.0)
    return daily.sort_values("date").reset_index(drop=True)
