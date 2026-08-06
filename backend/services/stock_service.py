import yfinance as yf
import pandas as pd


class StockService:

    def get_stock_data(self, ticker: str, period="5y"):

        data = yf.download(
            ticker,
            period=period
        )


        if data.empty:
            raise ValueError("Invalid ticker")


        # Remove MultiIndex columns
        data.columns = data.columns.get_level_values(0)
        data.columns.name = None


        data = data.reset_index()


        data = data[
            [
                'Date',
                'Open',
                'High',
                'Low',
                'Close',
                'Volume'
            ]
        ]


        # Remove rows containing NaN
        data = data.dropna()


        # Convert dataframe to JSON-safe values
        data = data.replace(
            [float("inf"), float("-inf")],
            None
        )


        return data