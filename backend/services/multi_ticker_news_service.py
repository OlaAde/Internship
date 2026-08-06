"""
Aggregate multi-ticker historical headlines into daily sentiment features.

Sources (under data/raw/):
  - apple_news_data.csv              (AAPL, scored polarity)
  - tech_stocks_news_watchlist.csv   (HF Tech-Stocks-News, VADER)
  - fnspid_watchlist_headlines.csv   (FNSPID filter, VADER)
  - stock_news_sentiment_watchlist.csv (labeled polarity)
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from services.historical_news_service import SENTIMENT_COLUMNS

BACKEND_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = BACKEND_ROOT / "data" / "raw"

WATCHLIST = [
    "AAPL",
    "MSFT",
    "NVDA",
    "AMZN",
    "GOOGL",
    "META",
    "TSLA",
    "JPM",
    "V",
    "XOM",
]

TICKER_ALIASES = {
    "GOOG": "GOOGL",
    "FB": "META",
}


def _normalize_ticker(value: str) -> str | None:
    ticker = (value or "").strip().upper()
    if not ticker:
        return None
    ticker = TICKER_ALIASES.get(ticker, ticker)
    return ticker if ticker in WATCHLIST else None


def _parse_dates(series: pd.Series) -> pd.Series:
    return (
        pd.to_datetime(series, utc=True, errors="coerce")
        .dt.tz_convert(None)
        .dt.normalize()
    )


def _score_vader(titles: pd.Series, max_chars: int = 512) -> pd.Series:
    """Score titles with VADER, caching identical truncated strings."""
    analyzer = SentimentIntensityAnalyzer()
    cache: dict[str, float] = {}
    scores = []
    for raw in titles.fillna("").astype(str):
        text = raw[:max_chars]
        if text not in cache:
            cache[text] = analyzer.polarity_scores(text)["compound"]
        scores.append(cache[text])
    return pd.Series(scores, index=titles.index)


def _load_scored_csv(path: Path, already_scored: bool) -> pd.DataFrame:
    if not path.exists() or path.stat().st_size == 0:
        return pd.DataFrame(columns=["date", "ticker", "sentiment_polarity"])

    usecols = None
    df = pd.read_csv(path, usecols=usecols)
    if "ticker" not in df.columns:
        df["ticker"] = "AAPL"
    df["ticker"] = df["ticker"].map(_normalize_ticker)
    df = df.dropna(subset=["ticker"]).copy()

    date_col = "date" if "date" in df.columns else None
    if date_col is None:
        return pd.DataFrame(columns=["date", "ticker", "sentiment_polarity"])

    df["date"] = _parse_dates(df[date_col])
    title_col = "title" if "title" in df.columns else None

    if already_scored and "sentiment_polarity" in df.columns:
        df["sentiment_polarity"] = pd.to_numeric(
            df["sentiment_polarity"], errors="coerce"
        )
    else:
        if title_col is None:
            return pd.DataFrame(columns=["date", "ticker", "sentiment_polarity"])
        # Collapse exact duplicates before scoring to keep VADER cheap.
        before = len(df)
        df = df.drop_duplicates(subset=["date", "ticker", title_col])
        print(
            f"Scoring VADER for {path.name} "
            f"({len(df):,} unique / {before:,} raw headlines)..."
        )
        df["sentiment_polarity"] = _score_vader(df[title_col])

    df = df.dropna(subset=["date", "sentiment_polarity", "ticker"])
    return df[["date", "ticker", "sentiment_polarity"]]


def load_headline_sentiments() -> pd.DataFrame:
    """Load and unify all offline headline polarity sources."""
    parts = [
        _load_scored_csv(RAW_DIR / "apple_news_data.csv", already_scored=True),
        _load_scored_csv(
            RAW_DIR / "stock_news_sentiment_watchlist.csv",
            already_scored=True,
        ),
        _load_scored_csv(
            RAW_DIR / "tech_stocks_news_watchlist.csv",
            already_scored=False,
        ),
        _load_scored_csv(
            RAW_DIR / "fnspid_watchlist_headlines.csv",
            already_scored=False,
        ),
    ]
    valid = [p for p in parts if not p.empty]
    if not valid:
        return pd.DataFrame(columns=["date", "ticker", "sentiment_polarity"])

    combined = pd.concat(valid, ignore_index=True)
    # Prefer denser recent/offline scored rows; drop exact duplicates.
    combined = combined.drop_duplicates(
        subset=["date", "ticker", "sentiment_polarity"],
        keep="last",
    )
    return combined.sort_values(["ticker", "date"]).reset_index(drop=True)


def aggregate_daily(headlines: pd.DataFrame | None = None) -> pd.DataFrame:
    """Aggregate article-level polarity into daily ticker sentiment features."""
    if headlines is None:
        headlines = load_headline_sentiments()
    if headlines.empty:
        return pd.DataFrame(columns=["date", "ticker", *SENTIMENT_COLUMNS])

    df = headlines.copy()
    df["positive"] = df["sentiment_polarity"] > 0
    df["negative"] = df["sentiment_polarity"] < 0

    daily = (
        df.groupby(["date", "ticker"], as_index=False)
        .agg(
            avg_sentiment_vader=("sentiment_polarity", "mean"),
            avg_sentiment_FinBert=("sentiment_polarity", "mean"),
            sentiment_std=("sentiment_polarity", "std"),
            positive_ratio=("positive", "mean"),
            negative_ratio=("negative", "mean"),
            article_count=("sentiment_polarity", "count"),
        )
    )
    daily["sentiment_std"] = daily["sentiment_std"].fillna(0.0)
    return daily


def save_daily_sentiment(path: Path | None = None) -> pd.DataFrame:
    out_path = path or (RAW_DIR / "multi_ticker_daily_sentiment.csv")
    daily = aggregate_daily()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    daily.to_csv(out_path, index=False)
    print(f"Saved {len(daily):,} daily ticker-sentiment rows → {out_path}")
    if not daily.empty:
        print(
            "Coverage:",
            daily["date"].min().date(),
            "→",
            daily["date"].max().date(),
        )
        print(daily.groupby("ticker")["date"].agg(["count", "min", "max"]))
    return daily
