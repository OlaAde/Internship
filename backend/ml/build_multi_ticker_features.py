"""
Build multi-ticker training features with news + market regime context.

Usage (from backend/):
    python -m ml.build_multi_ticker_features --reuse-daily
"""

from __future__ import annotations

from pathlib import Path
import argparse

import pandas as pd

from services.stock_feature_service import FeatureService
from services.multi_ticker_news_service import (
    WATCHLIST,
    SENTIMENT_COLUMNS,
    save_daily_sentiment,
)
from services.market_context_service import (
    MARKET_FEATURE_COLUMNS,
    attach_market_features,
    build_market_frame,
    download_benchmark,
)

BACKEND_ROOT = Path(__file__).resolve().parent.parent
FEATURES_PATH = BACKEND_ROOT / "data" / "processed" / "features.csv"
DAILY_SENTIMENT_PATH = (
    BACKEND_ROOT / "data" / "raw" / "multi_ticker_daily_sentiment.csv"
)

MIN_DATE = "2010-09-12"
MAX_DATE = "2026-07-20"


def _download_ohlcv(ticker: str) -> pd.DataFrame:
    raw = download_benchmark(ticker, MIN_DATE, "2026-07-21")
    # download_benchmark only keeps Close — use yfinance full OHLCV here.
    import yfinance as yf

    full = yf.download(
        ticker,
        start=MIN_DATE,
        end="2026-07-21",
        progress=False,
        auto_adjust=False,
    )
    if full.empty:
        raise RuntimeError(f"No OHLCV returned for {ticker}")
    if isinstance(full.columns, pd.MultiIndex):
        full.columns = full.columns.get_level_values(0)
    full = full.reset_index()
    full.columns.name = None
    date_col = "Date" if "Date" in full.columns else full.columns[0]
    full = full.rename(columns={date_col: "Date"})
    keep = ["Date", "Open", "High", "Low", "Close", "Volume"]
    out = full[keep].copy()
    out["Date"] = pd.to_datetime(out["Date"]).dt.tz_localize(None).dt.normalize()
    return out[(out["Date"] >= MIN_DATE) & (out["Date"] <= MAX_DATE)].reset_index(
        drop=True
    )


def _add_lags(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for lag in [1, 2, 3, 5, 10]:
        out[f"Return_lag_{lag}"] = out["Close"].pct_change(lag)
        out[f"Volume_lag_{lag}"] = out["Volume"].pct_change(lag)
    out["Close_change_5d"] = out["Close"].pct_change(5)
    out["Close_change_10d"] = out["Close"].pct_change(10)
    out["Volatility_10"] = out["Close"].pct_change().rolling(10).std()
    return out


def build_ticker_frame(
    ticker: str,
    daily_sentiment: pd.DataFrame,
    market_df: pd.DataFrame,
    feature_service: FeatureService,
) -> pd.DataFrame:
    stock = _download_ohlcv(ticker)
    stock = feature_service.add_features(stock)
    stock = _add_lags(stock)
    stock = attach_market_features(stock, market_df)

    sent = daily_sentiment[daily_sentiment["ticker"] == ticker].copy()
    if not sent.empty:
        sent = sent.drop(columns=["ticker"])
        stock = stock.merge(sent, left_on="Date", right_on="date", how="left")
        stock = stock.drop(columns=["date"], errors="ignore")
    else:
        print(f"  warning: no sentiment rows for {ticker}")

    for column in SENTIMENT_COLUMNS:
        if column not in stock.columns:
            stock[column] = 0.0
        stock[column] = stock[column].fillna(0.0)

    stock["Forward_2d_Close"] = stock["Close"].shift(-2)
    stock["Forward_2d_Return"] = (
        stock["Forward_2d_Close"] - stock["Close"]
    ) / stock["Close"]
    stock["Target_abs"] = (stock["Forward_2d_Return"] > 0).astype(float)
    stock["Target_vs_spy"] = (
        stock["Forward_2d_Return"] > stock["SPY_Forward_2d_Return"]
    ).astype(float)
    # Default training label remains absolute direction.
    stock["Target"] = stock["Target_abs"]

    required = [
        "SMA_20",
        "EMA_20",
        "RSI_14",
        "BB_upper",
        "BB_lower",
        "ATR_14",
        "Forward_2d_Close",
        "Forward_2d_Return",
        "Target",
        "Target_abs",
        "Target_vs_spy",
        "SPY_Forward_2d_Return",
        "Return_lag_1",
        "Return_lag_10",
        "Volume_lag_1",
        "Volume_lag_10",
        "Volatility_10",
        *MARKET_FEATURE_COLUMNS,
    ]
    stock = stock.dropna(subset=required).copy()
    for col in ["Target", "Target_abs", "Target_vs_spy"]:
        stock[col] = stock[col].astype(int)
    stock.insert(0, "Ticker", ticker)
    return stock


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--tickers",
        type=str,
        default=",".join(WATCHLIST),
        help="Comma-separated tickers (default: full watchlist)",
    )
    parser.add_argument(
        "--reuse-daily",
        action="store_true",
        help="Reuse existing multi_ticker_daily_sentiment.csv if present",
    )
    args = parser.parse_args()
    tickers = [t.strip().upper() for t in args.tickers.split(",") if t.strip()]

    if args.reuse_daily and DAILY_SENTIMENT_PATH.exists():
        print(f"Reusing {DAILY_SENTIMENT_PATH}")
        daily = pd.read_csv(DAILY_SENTIMENT_PATH)
        daily["date"] = pd.to_datetime(daily["date"]).dt.normalize()
    else:
        daily = save_daily_sentiment(DAILY_SENTIMENT_PATH)

    print("Downloading SPY / QQQ / VIX market context...")
    market_df = build_market_frame(MIN_DATE, "2026-07-21")
    feature_service = FeatureService()
    frames = []
    for ticker in tickers:
        print(f"Building features for {ticker}...")
        frame = build_ticker_frame(ticker, daily, market_df, feature_service)
        nz = int((frame["article_count"] > 0).sum())
        print(
            f"  rows={len(frame)} sentiment_days={nz} "
            f"({100 * nz / max(len(frame), 1):.1f}%) "
            f"{frame['Date'].min().date()} → {frame['Date'].max().date()}"
        )
        frames.append(frame)

    features = pd.concat(frames, ignore_index=True)
    features = features.sort_values(["Ticker", "Date"]).reset_index(drop=True)
    FEATURES_PATH.parent.mkdir(parents=True, exist_ok=True)
    features.to_csv(FEATURES_PATH, index=False)

    total = len(features)
    nonzero = int((features["article_count"] > 0).sum())
    print(f"\nSaved {FEATURES_PATH}")
    print(f"Total rows: {total:,}")
    print(
        f"Non-zero sentiment rows: {nonzero:,} "
        f"({100 * nonzero / max(total, 1):.1f}%)"
    )
    print(
        "Market feature columns:",
        ", ".join(c for c in MARKET_FEATURE_COLUMNS if c in features.columns),
    )


if __name__ == "__main__":
    main()
