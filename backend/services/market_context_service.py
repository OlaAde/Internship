"""Shared market-context features (SPY / QQQ / VIX) for training and inference."""

from __future__ import annotations

import pandas as pd
import yfinance as yf

MARKET_FEATURE_COLUMNS = [
    "SPY_Return_1d",
    "SPY_Return_5d",
    "SPY_Return_10d",
    "QQQ_Return_1d",
    "QQQ_Return_5d",
    "VIX_Close",
    "VIX_Change_1d",
    "VIX_Change_5d",
    "Rel_Return_1d",
    "Rel_Return_5d",
    "Rel_Return_10d",
    "Volume_Spike",
]


def download_benchmark(ticker: str, start: str, end: str) -> pd.DataFrame:
    raw = yf.download(
        ticker,
        start=start,
        end=end,
        progress=False,
        auto_adjust=False,
    )
    if raw.empty:
        return pd.DataFrame(columns=["Date", "Close"])
    if isinstance(raw.columns, pd.MultiIndex):
        raw.columns = raw.columns.get_level_values(0)
    raw = raw.reset_index()
    raw.columns.name = None
    date_col = "Date" if "Date" in raw.columns else raw.columns[0]
    out = raw[[date_col, "Close"]].copy()
    out = out.rename(columns={date_col: "Date", "Close": "Close"})
    out["Date"] = pd.to_datetime(out["Date"]).dt.tz_localize(None).dt.normalize()
    return out.sort_values("Date").drop_duplicates("Date")


def build_market_frame(start: str, end: str) -> pd.DataFrame:
    """Daily SPY/QQQ/VIX features aligned on calendar dates."""
    spy = download_benchmark("SPY", start, end).rename(columns={"Close": "SPY_Close"})
    qqq = download_benchmark("QQQ", start, end).rename(columns={"Close": "QQQ_Close"})
    vix = download_benchmark("^VIX", start, end).rename(columns={"Close": "VIX_Close"})

    market = spy.merge(qqq, on="Date", how="outer").merge(vix, on="Date", how="outer")
    market = market.sort_values("Date").reset_index(drop=True)

    market["SPY_Return_1d"] = market["SPY_Close"].pct_change(1)
    market["SPY_Return_5d"] = market["SPY_Close"].pct_change(5)
    market["SPY_Return_10d"] = market["SPY_Close"].pct_change(10)
    market["QQQ_Return_1d"] = market["QQQ_Close"].pct_change(1)
    market["QQQ_Return_5d"] = market["QQQ_Close"].pct_change(5)
    market["VIX_Change_1d"] = market["VIX_Close"].pct_change(1)
    market["VIX_Change_5d"] = market["VIX_Close"].pct_change(5)

    # Forward SPY return used only for training targets (must not leak into X).
    market["SPY_Forward_2d_Return"] = (
        market["SPY_Close"].shift(-2) / market["SPY_Close"] - 1.0
    )
    return market


def attach_market_features(
    stock_df: pd.DataFrame,
    market_df: pd.DataFrame,
) -> pd.DataFrame:
    """Merge market context and stock-vs-SPY relative returns into a stock frame."""
    out = stock_df.copy()
    out["Date"] = pd.to_datetime(out["Date"]).dt.normalize()
    market = market_df.copy()
    market["Date"] = pd.to_datetime(market["Date"]).dt.normalize()

    keep_cols = [
        "Date",
        "SPY_Return_1d",
        "SPY_Return_5d",
        "SPY_Return_10d",
        "QQQ_Return_1d",
        "QQQ_Return_5d",
        "VIX_Close",
        "VIX_Change_1d",
        "VIX_Change_5d",
        "SPY_Forward_2d_Return",
    ]
    out = out.merge(market[keep_cols], on="Date", how="left")

    out["Rel_Return_1d"] = out["Return_lag_1"] - out["SPY_Return_1d"]
    out["Rel_Return_5d"] = out["Close_change_5d"] - out["SPY_Return_5d"]
    out["Rel_Return_10d"] = out["Close_change_10d"] - out["SPY_Return_10d"]
    if "Volume_Ratio" in out.columns:
        out["Volume_Spike"] = out["Volume_Ratio"]
    else:
        out["Volume_Spike"] = 1.0

    for column in MARKET_FEATURE_COLUMNS:
        if column not in out.columns:
            out[column] = 0.0
        out[column] = out[column].fillna(0.0)
    return out
