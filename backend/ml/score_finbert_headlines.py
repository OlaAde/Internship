"""
Score unique headlines with FinBERT and rebuild daily sentiment columns.

Caches per-title scores so re-runs are cheap.
Usage (from backend/):
    python -m ml.score_finbert_headlines
"""

from __future__ import annotations

from pathlib import Path
import hashlib

import pandas as pd
from transformers import pipeline
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from services.multi_ticker_news_service import (
    RAW_DIR,
    _normalize_ticker,
    _parse_dates,
    _score_vader,
)

CACHE_PATH = RAW_DIR / "finbert_title_cache.csv"
OUT_DAILY = RAW_DIR / "multi_ticker_daily_sentiment.csv"
MAX_CHARS = 512
BATCH_SIZE = 32


def _title_key(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8", errors="ignore")).hexdigest()


def _load_raw_headlines() -> pd.DataFrame:
    frames = []
    sources = [
        ("apple_news_data.csv", True),
        ("stock_news_sentiment_watchlist.csv", True),
        ("tech_stocks_news_watchlist.csv", False),
        ("fnspid_watchlist_headlines.csv", False),
    ]
    for name, has_polarity in sources:
        path = RAW_DIR / name
        if not path.exists() or path.stat().st_size == 0:
            continue
        df = pd.read_csv(path)
        if "ticker" not in df.columns:
            df["ticker"] = "AAPL"
        df["ticker"] = df["ticker"].map(_normalize_ticker)
        df = df.dropna(subset=["ticker"])
        if "date" not in df.columns:
            continue
        df["date"] = _parse_dates(df["date"])
        title_col = "title" if "title" in df.columns else None
        if title_col is None:
            continue
        df["title"] = df[title_col].fillna("").astype(str).str.slice(0, MAX_CHARS)
        if has_polarity and "sentiment_polarity" in df.columns:
            df["pre_score"] = pd.to_numeric(df["sentiment_polarity"], errors="coerce")
        else:
            df["pre_score"] = pd.NA
        frames.append(df[["date", "ticker", "title", "pre_score"]])
    if not frames:
        return pd.DataFrame(columns=["date", "ticker", "title", "pre_score"])
    out = pd.concat(frames, ignore_index=True)
    out = out.dropna(subset=["date", "ticker"])
    out = out[out["title"].str.len() > 0]
    return out.drop_duplicates(subset=["date", "ticker", "title"]).reset_index(drop=True)


def _finbert_score_texts(texts: list[str]) -> list[float]:
    clf = pipeline(
        "sentiment-analysis",
        model="ProsusAI/finbert",
        truncation=True,
        max_length=64,
    )
    scores: list[float] = []
    for i in range(0, len(texts), BATCH_SIZE):
        batch = texts[i : i + BATCH_SIZE]
        results = clf(batch)
        for result in results:
            label = str(result["label"]).lower()
            score = float(result["score"])
            if label == "positive":
                scores.append(score)
            elif label == "negative":
                scores.append(-score)
            else:
                scores.append(0.0)
        if i % (BATCH_SIZE * 20) == 0:
            print(f"  FinBERT scored {min(i + BATCH_SIZE, len(texts)):,}/{len(texts):,}")
    return scores


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    headlines = _load_raw_headlines()
    print(f"Headline rows: {len(headlines):,}")
    if headlines.empty:
        raise SystemExit("No headlines found to score.")

    headlines["title_key"] = headlines["title"].map(_title_key)
    unique = headlines.drop_duplicates("title_key")[["title_key", "title"]].copy()
    print(f"Unique titles: {len(unique):,}")

    cache = pd.DataFrame(columns=["title_key", "vader", "finbert"])
    if CACHE_PATH.exists():
        cache = pd.read_csv(CACHE_PATH)
        print(f"Loaded cache: {len(cache):,} titles")

    cached_keys = set(cache["title_key"]) if len(cache) else set()
    missing = unique[~unique["title_key"].isin(cached_keys)].copy()
    print(f"Titles needing FinBERT: {len(missing):,}")

    if not missing.empty:
        print("Scoring VADER for missing titles...")
        missing["vader"] = _score_vader(missing["title"], max_chars=MAX_CHARS)
        print("Scoring FinBERT for missing titles (this can take a while)...")
        missing["finbert"] = _finbert_score_texts(missing["title"].tolist())
        cache = pd.concat(
            [cache, missing[["title_key", "vader", "finbert"]]],
            ignore_index=True,
        )
        cache = cache.drop_duplicates("title_key", keep="last")
        cache.to_csv(CACHE_PATH, index=False)
        print(f"Updated cache → {CACHE_PATH}")

    merged = headlines.merge(cache, on="title_key", how="left")
    # Prefer dataset polarity for vader when available (apple / labeled sets).
    merged["vader_score"] = merged["pre_score"].where(
        merged["pre_score"].notna(), merged["vader"]
    )
    merged["finbert_score"] = merged["finbert"]

    merged["positive"] = merged["finbert_score"] > 0
    merged["negative"] = merged["finbert_score"] < 0
    daily = (
        merged.groupby(["date", "ticker"], as_index=False)
        .agg(
            avg_sentiment_vader=("vader_score", "mean"),
            avg_sentiment_FinBert=("finbert_score", "mean"),
            sentiment_std=("finbert_score", "std"),
            positive_ratio=("positive", "mean"),
            negative_ratio=("negative", "mean"),
            article_count=("title", "count"),
        )
    )
    daily["sentiment_std"] = daily["sentiment_std"].fillna(0.0)
    daily.to_csv(OUT_DAILY, index=False)
    print(f"Saved daily sentiment with real FinBERT → {OUT_DAILY}")
    print(daily.groupby("ticker")["date"].count())


if __name__ == "__main__":
    main()
