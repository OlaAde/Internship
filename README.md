# Retail Stock Sentiment & Trend Predictor (SignalForge)

Local web dashboard that combines OHLCV technicals and news sentiment to
forecast whether a watchlist stock will move **Up**, **Down**, or **Flat**
over the next ~48 hours.

## Features

1. **Interactive ticker dashboard** — choose from 10 high-volume symbols and
   view a 14-day price chart.
2. **Sentiment aggregator** — Bullish / Bearish / Neutral aggregate score plus
   the latest 10 headlines.
3. **ML directional prediction** — XGBoost Up / Flat / Down signal with
   confidence percentage.

## Stack

| Layer | Tech |
|---|---|
| Frontend | React, Vite, TypeScript, Recharts |
| Backend | FastAPI, Uvicorn |
| Market data | yfinance |
| News / sentiment | Alpha Vantage NEWS_SENTIMENT |
| ML | XGBoost (48h ternary classifier) |

## Project structure

```
backend/
  main.py
  routers/          # /stock /news /predict
  services/         # data, features, prediction
  ml/               # prepare / train / evaluate
  data/processed/   # feature matrix
Stock price predictionui/
  src/              # SignalForge dashboard
```

## Setup

### 1. Backend

```bash
cd backend
python -m venv .venv   # or use the repo .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create `backend/.env`:

```
ALPHA_VANTAGE_KEY=your_key_here
NEWS_API_KEY=optional_legacy_key
```

Train / evaluate (optional if `xgboost_model.pkl` already exists):

```bash
cd backend
# Optional: inject Kaggle/Desktop apple_news_data.csv + recent Alpha news
python -m ml.inject_apple_news_sentiment --months 10
python -m ml.train_model
python -m ml.evaluate_model
```

Place `apple_news_data.csv` in `backend/data/raw/` (or keep it on your Desktop).
It supplies AAPL headline sentiment from ~2016–2024. The inject step also
pulls recent months from Alpha Vantage (monthly windows) and NewsAPI (~last
month on free tier), caching them under `backend/data/raw/`.

Run the API:

```bash
cd backend
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Docs: http://127.0.0.1:8000/docs

### 2. Frontend

```bash
cd "Stock price predictionui"
npm install
npm run dev
```

Open http://127.0.0.1:5173 — Vite proxies `/api/*` to the backend.

## Deploy (Railway / Render)

See **[DEPLOY.md](DEPLOY.md)** for one-click Docker deploy on Render or Railway.
The image serves the API and the built UI together.

## API

| Endpoint | Purpose |
|---|---|
| `GET /stock/{ticker}` | OHLCV history |
| `GET /news/{ticker}` | Aggregate sentiment + latest 10 headlines |
| `GET /predict/{ticker}` | 48h Up / Flat / Down prediction |
| `GET /health` | Liveness check |

## Model notes

- Horizon: **2 trading sessions ahead** (~48 market hours)
- Training label: Up vs Down (`Forward_2d_Return > 0`)
- UI Flat state: assigned when `|P(up) - 0.5|` is below the confidence band
- Training window: **2010-09-12 → 2026-07-20**
- Validation: yearly walk-forward with an 8-year lookback inside that window
- Validation report: `backend/ml/evaluation_report.txt` (must beat 50% coin-flip)

## Author

Remi Toyin Catheria Claire Bara
