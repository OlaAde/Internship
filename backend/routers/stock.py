from fastapi import APIRouter, HTTPException
import pandas as pd

from services.stock_service import StockService

router = APIRouter()
stock_service = StockService()


@router.get("/stock/{ticker}")
def get_stock(ticker: str):
    ticker = ticker.strip().upper()
    if not ticker:
        raise HTTPException(status_code=400, detail="Ticker is required")

    try:
        data = stock_service.get_stock_data(ticker)
    except ValueError as exc:
        raise HTTPException(
            status_code=404,
            detail=f"No market data found for '{ticker}'. Check the symbol and try again.",
        ) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Failed to fetch market data for '{ticker}'.",
        ) from exc

    df = data.copy() if hasattr(data, "copy") else pd.DataFrame(data)
    if df.empty:
        raise HTTPException(
            status_code=404,
            detail=f"No market data found for '{ticker}'.",
        )

    df["Date"] = pd.to_datetime(df["Date"]).dt.strftime("%Y-%m-%d")

    records = df.to_dict(orient="records")
    for row in records:
        for key, value in list(row.items()):
            if pd.isna(value):
                row[key] = None

    return records
