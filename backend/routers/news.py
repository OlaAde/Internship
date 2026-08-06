from datetime import date, timedelta
from pathlib import Path

from fastapi import APIRouter, HTTPException, Query

from services.alpha_news_service import AlphaNewsService
from services.news_fallback_service import (
    resolve_fallback_news,
    save_ticker_cache,
)

router = APIRouter()
_alpha_news_service: AlphaNewsService | None = None

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def get_alpha_news_service() -> AlphaNewsService:
    global _alpha_news_service
    if _alpha_news_service is None:
        _alpha_news_service = AlphaNewsService()
    return _alpha_news_service


def _friendly_news_error(message: str) -> str:
    lower = (message or "").lower()
    if (
        "rate limit" in lower
        or "25 requests" in lower
        or "premium" in lower
        or "sparingly" in lower
        or "1 request per second" in lower
    ):
        return (
            "Primary news API rate-limited. "
            "Showing alternate headlines when available."
        )
    return "Primary news feed unavailable. Showing alternate headlines when available."


@router.get("/news/{company}")
def get_news(
    company: str,
    start_date: str | None = Query(
        default=None,
        description="YYYY-MM-DD. Defaults to 7 days ago.",
    ),
    end_date: str | None = Query(
        default=None,
        description="YYYY-MM-DD. Defaults to today.",
    ),
):
    company = company.strip().upper()
    if not company:
        raise HTTPException(status_code=400, detail="Ticker is required")

    today = date.today()
    resolved_end = end_date or today.isoformat()
    resolved_start = start_date or (today - timedelta(days=7)).isoformat()

    try:
        start = date.fromisoformat(resolved_start)
        end = date.fromisoformat(resolved_end)
        window_days = max(1, (end - start).days)
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail="Dates must be YYYY-MM-DD",
        ) from exc

    result = get_alpha_news_service().get_sentiment_bundle(
        company,
        days=window_days,
        headline_limit=10,
    )

    if isinstance(result, dict) and "error" in result:
        fallback = resolve_fallback_news(
            company,
            days=window_days,
            limit=10,
        )
        if fallback and fallback.get("headlines"):
            return {
                "ticker": company,
                "start_date": resolved_start,
                "end_date": resolved_end,
                "label": fallback.get("label", "Neutral"),
                "aggregate_score": fallback.get("aggregate_score", 0.0),
                "headlines": fallback.get("headlines", []),
                "days": fallback.get("days", []),
                "warning": _friendly_news_error(result["error"]),
            }
        return {
            "error": _friendly_news_error(result["error"]),
            "ticker": company,
            "start_date": resolved_start,
            "end_date": resolved_end,
            "label": "Neutral",
            "aggregate_score": 0.0,
            "headlines": [],
            "days": [],
        }

    payload = {
        "ticker": company,
        "start_date": resolved_start,
        "end_date": resolved_end,
        "label": result.get("label", "Neutral"),
        "aggregate_score": result.get("aggregate_score", 0.0),
        "headlines": result.get("headlines", []),
        "days": result.get("days", []),
    }
    try:
        save_ticker_cache(company, payload)
    except OSError:
        pass
    return payload
