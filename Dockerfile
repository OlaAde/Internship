# syntax=docker/dockerfile:1

# ---- Frontend build ----
FROM node:22-bookworm-slim AS frontend
WORKDIR /ui
COPY ["Stock price predictionui/package.json", "Stock price predictionui/package-lock.json", "./"]
RUN npm ci
COPY ["Stock price predictionui/", "./"]
# Same-origin API (FastAPI serves UI + /stock /news /predict)
ENV VITE_API_BASE_URL=
RUN npm run build

# ---- Backend runtime ----
FROM python:3.11-slim-bookworm AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    KMP_DUPLICATE_LIB_OK=TRUE \
    OMP_NUM_THREADS=1 \
    MKL_NUM_THREADS=1 \
    OPENBLAS_NUM_THREADS=1 \
    PORT=8000 \
    STATIC_DIR=/app/frontend_dist

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY backend/requirements-prod.txt ./requirements-prod.txt
RUN pip install --no-cache-dir -r requirements-prod.txt

COPY backend/ ./backend/
COPY --from=frontend /ui/dist ./frontend_dist

WORKDIR /app/backend

EXPOSE 8000
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
