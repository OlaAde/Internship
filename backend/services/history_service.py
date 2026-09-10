from __future__ import annotations

import json
from pathlib import Path


class HistoryService:
    """Serves curated walk-forward prediction history + performance slices."""

    def __init__(self) -> None:
        backend_root = Path(__file__).resolve().parent.parent
        self.path = backend_root / "data" / "processed" / "prediction_history.json"

    def get_history(self) -> dict:
        if not self.path.exists():
            raise FileNotFoundError(
                "prediction_history.json not found. "
                "Generate history data before loading this page."
            )
        with self.path.open() as f:
            return json.load(f)
