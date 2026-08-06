from pathlib import Path
import json

import joblib
import pandas as pd

from services.stock_service import StockService
from services.stock_feature_service import FeatureService
from services.alpha_news_service import AlphaNewsService
from services.market_context_service import (
    MARKET_FEATURE_COLUMNS,
    attach_market_features,
    build_market_frame,
)


FEATURE_COLUMNS = [
    "Open",
    "High",
    "Low",
    "Close",
    "Volume",
    "SMA_20",
    "EMA_20",
    "EMA_12",
    "EMA_26",
    "MACD",
    "MACD_signal",
    "MACD_hist",
    "RSI_14",
    "ROC_10",
    "BB_upper",
    "BB_lower",
    "BB_width",
    "ATR_14",
    "Volume_MA20",
    "Volume_Ratio",
    "Return_lag_1",
    "Volume_lag_1",
    "Return_lag_2",
    "Volume_lag_2",
    "Return_lag_3",
    "Volume_lag_3",
    "Return_lag_5",
    "Volume_lag_5",
    "Return_lag_10",
    "Volume_lag_10",
    "Close_change_5d",
    "Close_change_10d",
    "Volatility_10",
    "avg_sentiment_vader",
    "avg_sentiment_FinBert",
    "sentiment_std",
    "positive_ratio",
    "negative_ratio",
    "article_count",
    *MARKET_FEATURE_COLUMNS,
]

SENTIMENT_COLUMNS = [
    "avg_sentiment_vader",
    "avg_sentiment_FinBert",
    "sentiment_std",
    "positive_ratio",
    "negative_ratio",
    "article_count",
]


class PredictionService:
    """Live ~48h Up/Down/Flat prediction using technicals + news sentiment."""

    def __init__(self):
        self.stock_service = StockService()
        self.feature_service = FeatureService()
        self.news_service = AlphaNewsService()
        self.model = self._load_model()
        self.flat_band = self._load_flat_band()

    def _load_model(self):
        backend_root = Path(__file__).resolve().parent.parent
        candidates = [
            backend_root / "xgboost_model.pkl",
            backend_root / "ml" / "model" / "xgboost_model.pkl",
        ]
        for path in candidates:
            if path.exists():
                return joblib.load(path)
        raise FileNotFoundError(
            "xgboost_model.pkl not found. Train the model before predicting."
        )

    def _load_flat_band(self) -> float:
        meta_path = Path(__file__).resolve().parent.parent / "ml" / "model_meta.json"
        if meta_path.exists():
            try:
                return float(json.loads(meta_path.read_text())["flat_confidence_band"])
            except (KeyError, ValueError, TypeError, json.JSONDecodeError):
                pass
        return 0.08

    def _merge_sentiment(self, stock_df: pd.DataFrame, ticker: str):
        stock_df = stock_df.copy()
        for column in SENTIMENT_COLUMNS:
            stock_df[column] = pd.NA

        bundle = self.news_service.get_sentiment_bundle(
            ticker,
            days=21,
            headline_limit=10,
            feed_limit=50,
        )

        days = []
        if isinstance(bundle, dict) and "error" in bundle:
            # Fall back to cached recent daily sentiment from training inject.
            cache = (
                Path(__file__).resolve().parent.parent
                / "data"
                / "raw"
                / "recent_alpha_news_daily.csv"
            )
            if cache.exists():
                cached = pd.read_csv(cache)
                cached["date"] = pd.to_datetime(cached["date"]).dt.strftime(
                    "%Y-%m-%d"
                )
                days = cached.to_dict(orient="records")
                bundle = {
                    "label": "Neutral",
                    "aggregate_score": float(
                        cached["avg_sentiment_FinBert"].mean()
                    )
                    if len(cached)
                    else 0.0,
                    "headlines": [],
                    "days": days,
                    "error": None,
                }
            else:
                for column in SENTIMENT_COLUMNS:
                    stock_df[column] = 0.0
                return stock_df, bundle
        else:
            days = bundle.get("days") or []

        if not days:
            for column in SENTIMENT_COLUMNS:
                stock_df[column] = 0.0
            return stock_df, bundle

        sentiment_df = pd.DataFrame(days)
        sentiment_df["date"] = pd.to_datetime(sentiment_df["date"]).dt.date
        stock_df["Date"] = pd.to_datetime(stock_df["Date"]).dt.date

        merged = stock_df.drop(columns=SENTIMENT_COLUMNS, errors="ignore").merge(
            sentiment_df[
                ["date"] + [c for c in SENTIMENT_COLUMNS if c in sentiment_df.columns]
            ],
            left_on="Date",
            right_on="date",
            how="left",
        )
        merged.drop(columns=["date", "ticker"], inplace=True, errors="ignore")

        for column in SENTIMENT_COLUMNS:
            if column not in merged.columns:
                merged[column] = pd.NA
            merged[column] = merged[column].ffill().fillna(0.0)

        # If the latest bar still has no news (weekend / holiday lag),
        # attach the bundle aggregate so inference uses live sentiment.
        if len(merged) and float(merged.iloc[-1]["article_count"]) == 0:
            headlines = bundle.get("headlines") or []
            aggregate = float(bundle.get("aggregate_score") or 0.0)
            count = float(len(headlines))
            merged.loc[merged.index[-1], "avg_sentiment_vader"] = aggregate
            merged.loc[merged.index[-1], "avg_sentiment_FinBert"] = aggregate
            merged.loc[merged.index[-1], "sentiment_std"] = 0.0
            merged.loc[merged.index[-1], "positive_ratio"] = (
                1.0 if aggregate > 0.05 else 0.0
            )
            merged.loc[merged.index[-1], "negative_ratio"] = (
                1.0 if aggregate < -0.05 else 0.0
            )
            merged.loc[merged.index[-1], "article_count"] = count

        return merged, bundle

    def _build_feature_frame(self, ticker: str):
        stock_df = self.stock_service.get_stock_data(ticker, period="2y")
        if isinstance(stock_df, list):
            stock_df = pd.DataFrame(stock_df)
        if stock_df is None or len(stock_df) == 0:
            raise ValueError(f"No market data for {ticker}")

        stock_df = self.feature_service.add_features(stock_df.copy())
        stock_df, sentiment_bundle = self._merge_sentiment(stock_df, ticker)

        for lag in [1, 2, 3, 5, 10]:
            stock_df[f"Return_lag_{lag}"] = stock_df["Close"].pct_change(lag)
            stock_df[f"Volume_lag_{lag}"] = stock_df["Volume"].pct_change(lag)

        stock_df["Close_change_5d"] = stock_df["Close"].pct_change(5)
        stock_df["Close_change_10d"] = stock_df["Close"].pct_change(10)
        stock_df["Volatility_10"] = (
            stock_df["Close"].pct_change().rolling(10).std()
        )

        dates = pd.to_datetime(stock_df["Date"])
        start = (dates.min() - pd.Timedelta(days=40)).strftime("%Y-%m-%d")
        end = (dates.max() + pd.Timedelta(days=5)).strftime("%Y-%m-%d")
        market_df = build_market_frame(start, end)
        stock_df = attach_market_features(stock_df, market_df)

        required = [
            c
            for c in FEATURE_COLUMNS
            if c in stock_df.columns
        ]
        stock_df = stock_df.replace(
            [float("inf"), float("-inf")],
            pd.NA,
        ).dropna(subset=required)

        return stock_df, sentiment_bundle

    def predict(self, ticker: str) -> dict:
        ticker = ticker.upper().strip()
        if not ticker:
            raise ValueError("Ticker is required")

        df, sentiment_bundle = self._build_feature_frame(ticker)
        if df.empty:
            raise ValueError(f"Not enough history to predict for {ticker}")

        latest = df.iloc[[-1]]
        feature_names = list(
            getattr(self.model, "feature_names_in_", FEATURE_COLUMNS)
        )
        missing = [c for c in feature_names if c not in latest.columns]
        if missing:
            raise ValueError(f"Missing features for prediction: {missing}")
        features = latest[feature_names]

        probability_up = float(self.model.predict_proba(features)[0, 1])
        edge = abs(probability_up - 0.5)

        if edge < self.flat_band:
            direction = "flat"
            label = "FLAT"
            prediction = 1
            confidence = round(1.0 - (edge / self.flat_band) * 0.5, 4)
            confidence = min(max(confidence, 0.5), 0.99)
        elif probability_up >= 0.5:
            direction = "up"
            label = "UP"
            prediction = 2
            confidence = round(probability_up, 4)
        else:
            direction = "down"
            label = "DOWN"
            prediction = 0
            confidence = round(1.0 - probability_up, 4)

        as_of = pd.to_datetime(latest["Date"].iloc[0]).strftime("%Y-%m-%d")

        sentiment_error = None
        if isinstance(sentiment_bundle, dict) and "error" in sentiment_bundle:
            sentiment_error = sentiment_bundle["error"]

        # Soft 3-way breakdown for the UI
        if direction == "flat":
            flat_p = confidence
            remain = max(0.0, 1.0 - flat_p)
            up_p = remain * probability_up
            down_p = remain * (1.0 - probability_up)
        elif direction == "up":
            up_p = confidence
            down_p = 1.0 - probability_up
            flat_p = max(0.0, 1.0 - up_p - down_p)
        else:
            down_p = confidence
            up_p = probability_up
            flat_p = max(0.0, 1.0 - up_p - down_p)

        total = up_p + down_p + flat_p
        if total <= 0:
            up_p, flat_p, down_p = probability_up, 0.0, 1.0 - probability_up
            total = 1.0

        return {
            "ticker": ticker,
            "as_of": as_of,
            "horizon": "48h",
            "prediction": prediction,
            "direction": direction,
            "label": label,
            "confidence": confidence,
            "probabilities": {
                "down": round(down_p / total, 4),
                "flat": round(flat_p / total, 4),
                "up": round(up_p / total, 4),
            },
            "probability_up": round(probability_up, 4),
            "latest_close": round(float(latest["Close"].iloc[0]), 4),
            "sentiment_used": {
                "avg_sentiment_FinBert": float(
                    latest["avg_sentiment_FinBert"].iloc[0]
                ),
                "article_count": float(latest["article_count"].iloc[0]),
                "error": sentiment_error,
            },
        }
