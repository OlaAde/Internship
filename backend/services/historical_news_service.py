from pathlib import Path

import pandas as pd


SENTIMENT_COLUMNS = [
    "avg_sentiment_vader",
    "avg_sentiment_FinBert",
    "sentiment_std",
    "positive_ratio",
    "negative_ratio",
    "article_count",
]


class HistoricalNewsService:
    """
    Load offline AAPL headline CSVs (e.g. Kaggle apple_news_data.csv)
    and aggregate them into the daily sentiment feature schema used by ML.
    """

    CANDIDATE_PATHS = [
        Path(__file__).resolve().parent.parent / "data" / "raw" / "apple_news_data.csv",
        Path.home() / "Desktop" / "apple_news_data.csv",
        Path.home() / "Downloads" / "apple_news_data.csv",
    ]

    def __init__(self, csv_path: str | Path | None = None):
        self.csv_path = Path(csv_path) if csv_path else self._resolve_default_path()

    def _resolve_default_path(self) -> Path | None:
        for path in self.CANDIDATE_PATHS:
            if path.exists():
                return path
        return None

    def available(self) -> bool:
        return self.csv_path is not None and self.csv_path.exists()

    def load_daily_sentiment(self) -> pd.DataFrame:
        if not self.available():
            return pd.DataFrame(
                columns=["date", *SENTIMENT_COLUMNS]
            )

        df = pd.read_csv(self.csv_path)
        required = {"date", "sentiment_polarity"}
        missing = required - set(df.columns)
        if missing:
            raise ValueError(
                f"News CSV missing columns: {sorted(missing)}"
            )

        df = df.copy()
        df["date"] = (
            pd.to_datetime(df["date"], utc=True, errors="coerce")
            .dt.tz_convert(None)
            .dt.normalize()
        )
        df["sentiment_polarity"] = pd.to_numeric(
            df["sentiment_polarity"],
            errors="coerce",
        )
        df = df.dropna(subset=["date", "sentiment_polarity"])

        title_col = "title" if "title" in df.columns else df.columns[0]
        df["positive"] = df["sentiment_polarity"] > 0
        df["negative"] = df["sentiment_polarity"] < 0

        daily = (
            df.groupby("date", as_index=False)
            .agg(
                avg_sentiment_vader=("sentiment_polarity", "mean"),
                avg_sentiment_FinBert=("sentiment_polarity", "mean"),
                sentiment_std=("sentiment_polarity", "std"),
                positive_ratio=("positive", "mean"),
                negative_ratio=("negative", "mean"),
                article_count=(title_col, "count"),
            )
        )
        daily["sentiment_std"] = daily["sentiment_std"].fillna(0.0)
        return daily

    def merge_into_features(
        self,
        features: pd.DataFrame,
        extra_daily: pd.DataFrame | None = None,
        prefer_extra_on_overlap: bool = False,
    ) -> pd.DataFrame:
        """
        Overwrite sentiment columns on matching dates.

        `extra_daily` (e.g. recent Alpha Vantage aggregates) is combined with
        the offline CSV. By default the CSV wins on overlapping dates so the
        long historical file stays authoritative; set prefer_extra_on_overlap
        to let the live feed override.
        """
        out = features.copy()
        out["Date"] = pd.to_datetime(out["Date"]).dt.normalize()

        daily = self.load_daily_sentiment()
        if extra_daily is not None and not extra_daily.empty:
            extra = extra_daily.copy()
            extra["date"] = pd.to_datetime(extra["date"]).dt.normalize()
            if daily.empty:
                daily = extra
                print("Using recent live news only (no historical CSV).")
            elif prefer_extra_on_overlap:
                daily = pd.concat([daily, extra], ignore_index=True)
                daily = daily.drop_duplicates("date", keep="last")
            else:
                # CSV first, then fill gaps with recent feed
                daily = pd.concat([extra, daily], ignore_index=True)
                daily = daily.drop_duplicates("date", keep="last")
            daily = daily.sort_values("date").reset_index(drop=True)

        if daily.empty:
            print("No news sentiment available; features left unchanged.")
            return out

        for column in SENTIMENT_COLUMNS:
            if column not in out.columns:
                out[column] = 0.0

        merged = out.merge(
            daily,
            left_on="Date",
            right_on="date",
            how="left",
            suffixes=("", "_hist"),
        )

        matched = 0
        for column in SENTIMENT_COLUMNS:
            hist_col = f"{column}_hist"
            if hist_col not in merged.columns:
                continue
            mask = merged[hist_col].notna()
            matched = int(mask.sum())
            merged.loc[mask, column] = merged.loc[mask, hist_col]
            merged.drop(columns=[hist_col], inplace=True)

        merged.drop(columns=["date"], inplace=True, errors="ignore")

        print(
            f"Injected news sentiment into {matched} feature rows"
        )
        print(
            "Combined news coverage:",
            daily["date"].min().date(),
            "→",
            daily["date"].max().date(),
            f"({len(daily)} days)",
        )
        if self.csv_path:
            print(f"Historical CSV: {self.csv_path}")
        return merged
