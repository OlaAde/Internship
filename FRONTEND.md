# SignalForge — Frontend

React + TypeScript dashboard for the Retail Stock Sentiment & Trend Predictor.

**App folder:** `Stock price predictionui/`  
**Live UI:** https://signalforge-1m8z.onrender.com

---

## Overview

SignalForge is a single-page app. The user picks a ticker from a fixed watchlist and sees:

1. **14-day price chart** with quote summary (latest price, change, high/low, avg volume)
2. **News sentiment** — Bullish / Bearish / Neutral label plus the latest 10 headlines
3. **48-hour signal** — Up / Flat / Down from the backend XGBoost model, with confidence

All market data, sentiment, and predictions come from the FastAPI backend. The frontend does not train models; it only displays inference results.

---

## Stack

| Layer | Choice |
|---|---|
| Framework | React 19 |
| Language | TypeScript |
| Bundler | Vite 6 |
| Charts | Recharts |
| Styling | Global CSS (`src/index.css`) |

---

## Project structure

```
Stock price predictionui/
├── index.html
├── package.json
├── vite.config.ts          # /api → http://127.0.0.1:8000 proxy
├── public/
└── src/
    ├── main.tsx
    ├── App.tsx             # ticker state + parallel API fetches
    ├── index.css
    ├── types.ts
    ├── data/
    │   ├── watchlist.ts    # 10 high-volume symbols
    │   └── stockApi.ts     # API client
    └── components/
        ├── TickerSelector.tsx
        ├── QuoteSummary.tsx
        ├── PriceChart.tsx
        ├── SentimentPanel.tsx
        └── PredictionPanel.tsx
```

---

## Features

### Watchlist

Fixed list (API-safe): `AAPL`, `MSFT`, `NVDA`, `AMZN`, `GOOGL`, `META`, `TSLA`, `JPM`, `V`, `XOM`.

### Price dashboard

- Last **14 trading days** of OHLCV, charted as close price
- Quote block: latest price, 14d change %, high, low, average volume

### News sentiment

- Aggregate label: **Bullish / Bearish / Neutral**
- Summary score and article stats
- Latest **10 headlines** (title, source/time, score, link when available)

### Prediction

- Horizon: **48 hours**
- Classes: **UP / DOWN / FLAT**
- Confidence percentage from model probabilities

---

## API client

`src/data/stockApi.ts` talks to the backend:

| Frontend call | Backend route |
|---|---|
| `fetchStockQuote(symbol)` | `GET /stock/{ticker}` |
| `fetchSentiment(symbol)` | `GET /news/{ticker}` |
| `fetchPrediction(symbol)` | `GET /predict/{ticker}` |

On every ticker change, `App.tsx`:

- resets loading and error state
- fetches quote, sentiment, and prediction **in parallel**
- cancels stale responses if the user switches tickers quickly
- keeps quote / sentiment / prediction errors separate so one failure does not blank the page

### Base URL

| Environment | `VITE_API_BASE_URL` | Behavior |
|---|---|---|
| Local dev (default) | unset | uses `/api` → Vite proxy to `:8000` |
| Production / Docker | empty string | same-origin (`/stock`, `/news`, `/predict`) |

---

## How to run

Start the FastAPI backend first, then:

```bash
cd "Stock price predictionui"
npm install
npm run dev
```

Open the URL Vite prints (usually `http://localhost:5173`).

### Scripts

| Command | Purpose |
|---|---|
| `npm run dev` | Local Vite server with API proxy |
| `npm run build` | Typecheck + production bundle → `dist/` |
| `npm run preview` | Serve the production build locally |

---

## UI notes

- Brand: **SignalForge**
- Typography: Arial
- Background: plain white
- Loading, empty, and error states are handled per panel
- Model is never retrained from the UI — only live inference is shown
