import pandas as pd
from services.stock_service import StockService
from services.stock_feature_service import FeatureService


stock_service = StockService()
feature_service = FeatureService()


data = stock_service.get_stock_data(
    "META",
    period="1y"
)


# Convert list back to dataframe
df = pd.DataFrame(data)


df = feature_service.add_features(df)


print(df.columns)

print(
    df[
        [
            "Date",
            "Close",
            "SMA_20",
            "EMA_20",
            "RSI_14",
            "MACD",
            "MACD_hist",
            "BB_upper",
            "BB_lower",
            "ATR_14",
            "Volume_Ratio"
        ]
    ].tail()
)