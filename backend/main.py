import os

# Avoid native OpenMP / BLAS clashes between xgboost, numpy, and torch.
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import stock
from routers import news
from routers import predict

app = FastAPI(
    title="SignalForge API",
    description="Stock data, news sentiment, and next-day trend predictions.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(stock.router)
app.include_router(news.router)
app.include_router(predict.router)


@app.get("/health")
def health():
    return {"status": "ok"}
