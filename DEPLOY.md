# Deploy SignalForge (Option 1: Railway / Render)

One Docker image serves:
- FastAPI (`/stock`, `/news`, `/predict`, `/health`)
- Built React UI at `/`

## Prerequisites

1. Push this repo to GitHub (without `backend/.env`).
2. Have an **Alpha Vantage** API key ready.

## A) Render (easiest UI)

1. Go to [https://render.com](https://render.com) → **New** → **Blueprint**.
2. Connect the GitHub repo.
3. Render reads `render.yaml` and creates the `signalforge` web service.
4. Set secret env vars when prompted:
   - `ALPHA_VANTAGE_KEY`
   - `NEWS_API_KEY` (optional)
5. Deploy. Open the service URL (e.g. `https://signalforge.onrender.com`).

Free tier spins down after idle; first request may be slow.

## B) Railway

1. Go to [https://railway.app](https://railway.app) → **New Project** → **Deploy from GitHub**.
2. Select this repo (uses `Dockerfile` + `railway.json`).
3. Variables → add:
   - `ALPHA_VANTAGE_KEY`
   - `NEWS_API_KEY` (optional)
   - `STATIC_DIR=/app/frontend_dist` (already in Dockerfile; keep if overridden)
4. Settings → generate a public domain.
5. Open the Railway URL.

## Local Docker smoke test

```bash
# from repo root
docker build -t signalforge .
docker run --rm -p 8000:8000 \
  -e ALPHA_VANTAGE_KEY=your_key \
  signalforge
```

Then open http://127.0.0.1:8000

## Notes

- Training CSVs are **not** required at runtime; `xgboost_model.pkl` is baked into the image.
- Production image skips Torch/FinBERT (live news uses Alpha scores + VADER).
- Local `npm run dev` still uses the Vite `/api` proxy unchanged.
