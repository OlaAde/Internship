import pandas as pd

from services.stock_service import StockService
from services.alpha_news_service import AlphaNewsService
from services.stock_feature_service import FeatureService
from services.historical_news_service import HistoricalNewsService


class DataPreparation:

    def __init__(self):

        self.stock_service = StockService()
        self.alpha_news_service = AlphaNewsService()
        self.feature_service = FeatureService()
        self.historical_news_service = HistoricalNewsService()



    def run(self, ticker):

        # ==========================
        # 1. Get Stock Data
        # ==========================

        stock_df = pd.DataFrame(
            self.stock_service.get_stock_data(
                ticker,
                period="max"
            )
        )


        # ==========================
        # 2. Add Technical Indicators
        # ==========================

        stock_df = self.feature_service.add_features(
            stock_df
        )



        # ==========================
        # 3. Get News Sentiment
        # Prefer offline apple_news_data.csv for AAPL when available.
        # ==========================

        sentiment_df = pd.DataFrame()

        if (
            ticker.upper() == "AAPL"
            and self.historical_news_service.available()
        ):
            print(
                "Using historical apple_news_data.csv for sentiment features"
            )
            sentiment_df = self.historical_news_service.load_daily_sentiment()

            # Overlay recent Alpha Vantage months when available / fetchable.
            try:
                recent = self.alpha_news_service.load_recent_daily_frame(
                    ticker="AAPL",
                    months=10,
                    limit=1000,
                )
                if not recent.empty:
                    print(
                        "Overlaying recent Alpha news:",
                        recent["date"].min().date(),
                        "→",
                        recent["date"].max().date(),
                    )
                    sentiment_df = pd.concat(
                        [sentiment_df, recent],
                        ignore_index=True,
                    )
                    sentiment_df["date"] = pd.to_datetime(
                        sentiment_df["date"]
                    ).dt.normalize()
                    sentiment_df = (
                        sentiment_df
                        .drop_duplicates("date", keep="last")
                        .sort_values("date")
                        .reset_index(drop=True)
                    )
            except Exception as exc:
                print(f"Recent Alpha overlay skipped: {exc}")
        else:
            news_result = self.alpha_news_service.get_news(
                ticker
            )

            if isinstance(news_result, dict) and "error" in news_result:
                raise Exception(news_result["error"])

            sentiment_df = pd.DataFrame(
                news_result
            )



        if sentiment_df.empty:

            print("No sentiment data found")

            sentiment_df = pd.DataFrame(
                columns=[
                    "date",
                    "avg_sentiment_vader",
                    "avg_sentiment_FinBert",
                    "sentiment_std",
                    "positive_ratio",
                    "negative_ratio",
                    "article_count"
                ]
            )



        # ==========================
        # 4. Normalize Dates
        # ==========================

        stock_df["Date"] = (
            pd.to_datetime(
                stock_df["Date"]
            )
            .dt.date
        )


        if not sentiment_df.empty:

            sentiment_df["date"] = (
                pd.to_datetime(
                    sentiment_df["date"]
                )
                .dt.date
            )



        # ==========================
        # 5. Merge Stock + Sentiment
        # ==========================

        df = stock_df.merge(
            sentiment_df,
            left_on="Date",
            right_on="date",
            how="left"
        )



        df.drop(
            columns=[
                "ticker",
                "date"
            ],
            inplace=True,
            errors="ignore"
        )



        # ==========================
        # 6. Handle Missing Sentiment
        # ==========================

        sentiment_columns = [

            "avg_sentiment_vader",

            "avg_sentiment_FinBert",

            "sentiment_std",

            "positive_ratio",

            "negative_ratio",

            "article_count"

        ]


        for column in sentiment_columns:

            if column in df.columns:

                df[column] = (
                    df[column]
                    .fillna(0)
                )



        # ==========================
        # 7. Create 48-hour Target
        # ==========================
        # Two trading sessions ahead (~48 market hours)

        df["Forward_2d_Close"] = df["Close"].shift(-2)

        df["Forward_2d_Return"] = (
            (df["Forward_2d_Close"] - df["Close"]) / df["Close"]
        )

        # ==========================
        # 8. Add Lag Features
        # ==========================

        # Historical returns

        for lag in [1, 2, 3, 5, 10]:

            df[f"Return_lag_{lag}"] = (

                df["Close"]
                .pct_change(lag)

            )



        # Historical volume changes

        for lag in [1, 2, 3, 5, 10]:

            df[f"Volume_lag_{lag}"] = (

                df["Volume"]
                .pct_change(lag)

            )



        # Price momentum

        df["Close_change_5d"] = (

            df["Close"]
            .pct_change(5)

        )


        df["Close_change_10d"] = (

            df["Close"]
            .pct_change(10)

        )



        # Volatility

        df["Volatility_10"] = (

            df["Close"]
            .pct_change()
            .rolling(10)
            .std()

        )



        # ==========================
        # 9. Classification Target
        # ==========================
        # Binary training label for ~48h direction (1=Up, 0=Down).
        # Flat is assigned at inference when model confidence is low.

        df["Target"] = (
            df["Forward_2d_Return"] > 0
        ).astype(int)



        # ==========================
        # 10. Remove Invalid Rows
        # ==========================

        df.dropna(
            subset=[

                "SMA_20",

                "EMA_20",

                "RSI_14",

                "BB_upper",

                "BB_lower",

                "ATR_14",

                "Forward_2d_Close",

                "Forward_2d_Return",

                "Target",

                "Return_lag_1",

                "Return_lag_10",

                "Volume_lag_1",

                "Volume_lag_10",

                "Volatility_10"

            ],
            inplace=True
        )

        df["Target"] = df["Target"].astype(int)



        # ==========================
        # 11. Check Target Balance
        # ==========================

        print("\nTarget distribution:")
        print(
            df["Target"].value_counts()
        )



        # ==========================
        # 12. Save Dataset
        # ==========================

        df.to_csv(
            "./data/processed/features.csv",
            index=False
        )


        return df