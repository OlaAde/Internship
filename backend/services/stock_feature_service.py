import pandas as pd


class FeatureService:

    def add_features(self, df: pd.DataFrame):

        # ==========================
        # Trend Features
        # ==========================

        # Simple Moving Average
        df["SMA_20"] = (
            df["Close"]
            .rolling(window=20)
            .mean()
        )


        # Exponential Moving Average
        df["EMA_20"] = (
            df["Close"]
            .ewm(span=20, adjust=False)
            .mean()
        )


        # Short and Long EMA for MACD
        df["EMA_12"] = (
            df["Close"]
            .ewm(span=12, adjust=False)
            .mean()
        )


        df["EMA_26"] = (
            df["Close"]
            .ewm(span=26, adjust=False)
            .mean()
        )


        # ==========================
        # MACD
        # ==========================

        df["MACD"] = (
            df["EMA_12"] -
            df["EMA_26"]
        )


        df["MACD_signal"] = (
            df["MACD"]
            .ewm(span=9, adjust=False)
            .mean()
        )


        df["MACD_hist"] = (
            df["MACD"] -
            df["MACD_signal"]
        )


        # ==========================
        # RSI
        # ==========================

        delta = df["Close"].diff()

        gain = delta.where(delta > 0, 0)

        loss = -delta.where(delta < 0, 0)


        avg_gain = (
            gain
            .ewm(alpha=1/14, adjust=False)
            .mean()
        )


        avg_loss = (
            loss
            .ewm(alpha=1/14, adjust=False)
            .mean()
        )


        rs = avg_gain / avg_loss


        df["RSI_14"] = (
            100 -
            (100 / (1 + rs))
        )


        # ==========================
        # Momentum Feature
        # ==========================

        # Rate of Change
        df["ROC_10"] = (
            df["Close"]
            .pct_change(periods=10)
            * 100
        )


        # ==========================
        # Bollinger Bands
        # ==========================

        # Middle band = SMA20

        rolling_std = (
            df["Close"]
            .rolling(window=20)
            .std()
        )


        df["BB_upper"] = (
            df["SMA_20"]
            +
            (2 * rolling_std)
        )


        df["BB_lower"] = (
            df["SMA_20"]
            -
            (2 * rolling_std)
        )


        # Width shows volatility
        df["BB_width"] = (
            df["BB_upper"] -
            df["BB_lower"]
        )


        # ==========================
        # ATR
        # ==========================

        high_low = (
            df["High"] -
            df["Low"]
        )


        high_close = (
            abs(df["High"] - df["Close"].shift())
        )


        low_close = (
            abs(df["Low"] - df["Close"].shift())
        )


        true_range = pd.concat(
            [
                high_low,
                high_close,
                low_close
            ],
            axis=1
        ).max(axis=1)


        df["ATR_14"] = (
            true_range
            .rolling(window=14)
            .mean()
        )


        # ==========================
        # Volume Features
        # ==========================


        df["Volume_MA20"] = (
            df["Volume"]
            .rolling(window=20)
            .mean()
        )


        df["Volume_Ratio"] = (
            df["Volume"] /
            df["Volume_MA20"]
        )

        df.dropna(inplace=True)
        return df