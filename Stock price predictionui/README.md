# Stock Price Prediction UI

React + TypeScript front end for SignalForge.

## Features

- 10-symbol watchlist + 14-day chart
- Latest 10 headlines with Bullish / Bearish / Neutral aggregate
- 48-hour Up / Flat / Down XGBoost signal with confidence

## Run

Start the FastAPI backend first, then:

```bash
npm install
npm run dev
```

Vite proxies `/api` → `http://127.0.0.1:8000`.
