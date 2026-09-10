from pathlib import Path
import os

# Avoid native OpenMP / BLAS clashes between xgboost, numpy, and torch.
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from routers import stock
from routers import news
from routers import predict
from routers import history

app = FastAPI(
    title="SignalForge API",
    description="Stock data, news sentiment, and next-day trend predictions.",
    version="1.0.0",
)

_cors_origins = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    ).split(",")
    if origin.strip()
]

_allow_credentials = True
# Same-origin Docker deploy: UI is served by this app.
if os.getenv("STATIC_DIR"):
    _cors_origins = ["*"]
    _allow_credentials = False

app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins,
    allow_credentials=_allow_credentials,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(stock.router)
app.include_router(news.router)
app.include_router(predict.router)
app.include_router(history.router)


@app.get("/health")
def health():
    return {"status": "ok"}


_static_dir = os.getenv("STATIC_DIR", "").strip()
_static_path = Path(_static_dir) if _static_dir else None
if _static_path and _static_path.is_dir():
    assets = _static_path / "assets"
    if assets.is_dir():
        app.mount("/assets", StaticFiles(directory=assets), name="assets")

    @app.get("/")
    def spa_index():
        return FileResponse(_static_path / "index.html")

    @app.get("/{full_path:path}")
    def spa_fallback(full_path: str):
        # Do not swallow API / docs / health routes.
        if full_path.startswith(
            (
                "stock/",
                "news/",
                "predict/",
                "history",
                "health",
                "docs",
                "openapi",
                "redoc",
            )
        ):
            from fastapi import HTTPException

            raise HTTPException(status_code=404, detail="Not found")
        candidate = _static_path / full_path
        if candidate.is_file():
            return FileResponse(candidate)
        return FileResponse(_static_path / "index.html")
