"""
Inject historical apple_news_data.csv + recent live news into features.csv.

Sources:
  1) Offline Kaggle/Desktop apple_news_data.csv (~2016–2024)
  2) Alpha Vantage NEWS_SENTIMENT for the last N months (chunked)
  3) NewsAPI recent headlines (typically last ~30 days on free tier)

Usage (from backend/):
    python -m ml.inject_apple_news_sentiment --months 10
"""

from pathlib import Path
import argparse
import shutil
import time

import pandas as pd

from services.historical_news_service import HistoricalNewsService, SENTIMENT_COLUMNS
from services.alpha_news_service import AlphaNewsService
from services.newsapi_recent_service import fetch_newsapi_daily

BACKEND_ROOT = Path(__file__).resolve().parent.parent
FEATURES_PATH = BACKEND_ROOT / "data" / "processed" / "features.csv"
RAW_DIR = BACKEND_ROOT / "data" / "raw"
RAW_COPY = RAW_DIR / "apple_news_data.csv"
RECENT_CACHE = RAW_DIR / "recent_alpha_news_daily.csv"
NEWSAPI_CACHE = RAW_DIR / "recent_newsapi_daily.csv"


def ensure_local_copy(service: HistoricalNewsService) -> None:
    if not service.available():
        raise FileNotFoundError(
            "apple_news_data.csv not found. Place it in backend/data/raw/ "
            "or ~/Desktop/apple_news_data.csv"
        )
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    if service.csv_path.resolve() != RAW_COPY.resolve():
        print(f"Copying {service.csv_path} → {RAW_COPY}")
        shutil.copy2(service.csv_path, RAW_COPY)


def fetch_alpha_recent(months: int, ticker: str = "AAPL") -> pd.DataFrame:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    alpha = AlphaNewsService()
    try:
        recent = alpha.load_recent_daily_frame(
            ticker=ticker,
            months=months,
            limit=1000,
        )
        time.sleep(1.05)
        if recent.empty:
            print("Alpha Vantage returned no recent articles.")
        else:
            recent.to_csv(RECENT_CACHE, index=False)
            print(
                f"Fetched Alpha recent news: {recent['date'].min().date()} → "
                f"{recent['date'].max().date()} ({len(recent)} days)"
            )
            print(f"Cached to {RECENT_CACHE}")
        return recent
    except Exception as exc:
        print(f"Alpha recent-news fetch failed: {exc}")
        if RECENT_CACHE.exists():
            print(f"Falling back to cache {RECENT_CACHE}")
            cached = pd.read_csv(RECENT_CACHE)
            cached["date"] = pd.to_datetime(cached["date"]).dt.normalize()
            return cached
        print("No Alpha recent-news cache available.")
        return pd.DataFrame()


def fetch_newsapi_recent(days: int = 30) -> pd.DataFrame:
    try:
        recent = fetch_newsapi_daily(query="Apple OR AAPL", days=days)
        if recent.empty:
            print("NewsAPI returned no recent articles.")
        else:
            recent.to_csv(NEWSAPI_CACHE, index=False)
            print(
                f"Fetched NewsAPI recent news: {recent['date'].min().date()} → "
                f"{recent['date'].max().date()} ({len(recent)} days)"
            )
            print(f"Cached to {NEWSAPI_CACHE}")
        return recent
    except Exception as exc:
        print(f"NewsAPI recent-news fetch failed: {exc}")
        if NEWSAPI_CACHE.exists():
            print(f"Falling back to cache {NEWSAPI_CACHE}")
            cached = pd.read_csv(NEWSAPI_CACHE)
            cached["date"] = pd.to_datetime(cached["date"]).dt.normalize()
            return cached
        return pd.DataFrame()


def combine_recent_frames(*frames: pd.DataFrame) -> pd.DataFrame:
    valid = [f for f in frames if f is not None and not f.empty]
    if not valid:
        return pd.DataFrame()
    combined = pd.concat(valid, ignore_index=True)
    combined["date"] = pd.to_datetime(combined["date"]).dt.normalize()
    return (
        combined.drop_duplicates("date", keep="last")
        .sort_values("date")
        .reset_index(drop=True)
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--months",
        type=int,
        default=10,
        help="How many recent months to request from Alpha Vantage (default: 10)",
    )
    parser.add_argument(
        "--ticker",
        default="AAPL",
        help="Ticker for the recent Alpha Vantage pull",
    )
    parser.add_argument(
        "--skip-live",
        action="store_true",
        help="Only inject the offline CSV (no Alpha/NewsAPI pull)",
    )
    args = parser.parse_args()

    service = HistoricalNewsService()
    ensure_local_copy(service)
    service = HistoricalNewsService(RAW_COPY)

    if not FEATURES_PATH.exists():
        raise FileNotFoundError(FEATURES_PATH)

    features = pd.read_csv(FEATURES_PATH)
    before = int(features[SENTIMENT_COLUMNS].abs().sum(axis=1).gt(0).sum())

    recent = pd.DataFrame()
    if not args.skip_live:
        alpha_recent = fetch_alpha_recent(months=args.months, ticker=args.ticker)
        # Free NewsAPI usually covers ~last month; still useful to densify recent days.
        newsapi_recent = fetch_newsapi_recent(days=30)
        recent = combine_recent_frames(alpha_recent, newsapi_recent)
    else:
        cached_frames = []
        if RECENT_CACHE.exists():
            cached = pd.read_csv(RECENT_CACHE)
            cached["date"] = pd.to_datetime(cached["date"]).dt.normalize()
            cached_frames.append(cached)
        if NEWSAPI_CACHE.exists():
            cached = pd.read_csv(NEWSAPI_CACHE)
            cached["date"] = pd.to_datetime(cached["date"]).dt.normalize()
            cached_frames.append(cached)
        recent = combine_recent_frames(*cached_frames)
        if not recent.empty:
            print("Using cached recent news only (--skip-live)")

    updated = service.merge_into_features(
        features,
        extra_daily=recent if not recent.empty else None,
        prefer_extra_on_overlap=True,
    )
    after = int(updated[SENTIMENT_COLUMNS].abs().sum(axis=1).gt(0).sum())

    dates = pd.to_datetime(updated["Date"])
    cutoff = dates.max() - pd.DateOffset(months=args.months)
    recent_mask = dates >= cutoff
    recent_nonzero = int(
        (updated.loc[recent_mask, SENTIMENT_COLUMNS].abs().sum(axis=1) > 0).sum()
    )
    print(
        f"Recent {args.months}m feature rows with sentiment: "
        f"{recent_nonzero} / {int(recent_mask.sum())}"
    )

    updated.to_csv(FEATURES_PATH, index=False)
    print(f"Saved {FEATURES_PATH}")
    print(f"Rows with non-zero sentiment: {before} → {after}")
    print("Date range:", dates.min().date(), "→", dates.max().date())


if __name__ == "__main__":
    main()
