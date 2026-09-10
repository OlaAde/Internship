from fastapi import APIRouter, HTTPException

from services.history_service import HistoryService

router = APIRouter()
_history_service: HistoryService | None = None


def get_history_service() -> HistoryService:
    global _history_service
    if _history_service is None:
        _history_service = HistoryService()
    return _history_service


@router.get("/history")
def prediction_history():
    try:
        return get_history_service().get_history()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to load prediction history: {exc}",
        ) from exc
