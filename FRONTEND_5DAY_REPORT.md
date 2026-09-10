# SignalForge Frontend — 5-Day Development Report

**Project:** Retail Stock Sentiment & Trend Predictor (SignalForge)  
**Focus:** Frontend (React + TypeScript + Vite)  
**App folder:** `Stock price predictionui/`  
**Live UI:** https://signalforge-1m8z.onrender.com  

This report documents the frontend work as a five-day plan: goals, tasks completed, files touched, and outcomes for each day.

---

## Day 1 — Project setup, branding, and page structure

### Goal
Create a working React app shell for SignalForge and define the main layout users see first.

### What was done
1. Initialized / organized a **Vite + React + TypeScript** frontend.
2. Set up entry files (`index.html`, `main.tsx`, `App.tsx`).
3. Designed the first viewport as one composition (not a dense dashboard wall): brand, short hero copy, and ticker selection.
4. Added global styling foundation in `src/index.css` (colors, spacing, layout regions: topbar, hero, dashboard grid, footer).
5. Defined product identity: **SignalForge** branding in the top bar and hero section.

### Key files
- `package.json`, `vite.config.ts`, `tsconfig.json`
- `src/main.tsx`, `src/App.tsx`
- `src/index.css`
- `public/favicon.svg`

### Outcome
A runnable local UI (`npm run dev`) with a clear page skeleton ready for interactive components.

---

## Day 2 — Watchlist selector and 14-day price chart

### Goal
Meet the PRD “interactive ticker dashboard” requirement: choose a stock and view recent prices.

### What was done
1. Created a fixed **10-ticker watchlist** (high-volume names to stay within API limits):  
   AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA, JPM, V, XOM.
2. Built `TickerSelector` so the user can switch symbols.
3. Built `QuoteSummary` for latest price, change, 14-day high/low, and average volume.
4. Built `PriceChart` with **Recharts** to plot the last **14 trading days**.
5. Added TypeScript types for quotes and price points (`types.ts`).

### Key files
- `src/data/watchlist.ts`
- `src/components/TickerSelector.tsx`
- `src/components/QuoteSummary.tsx`
- `src/components/PriceChart.tsx`
- `src/types.ts`

### Outcome
Selecting a ticker updates the chart area and quote summary (first wired to local/mock flow, then later to the live API).

---

## Day 3 — Sentiment panel and prediction panel (PRD UI)

### Goal
Show news mood and the 48-hour model decision in the interface.

### What was done
1. Built `SentimentPanel` to display:
   - aggregate label (**Bullish / Bearish / Neutral**)
   - summary stats (score, positive share, article count)
   - list of the **latest 10 headlines** (title, source/time, score, link when available)
2. Built `PredictionPanel` to display:
   - horizon (**48h**)
   - direction (**UP / DOWN / FLAT**)
   - confidence percentage
3. Extended shared types for sentiment summaries, headlines, and prediction results.
4. Styled panel states (loading, empty, error) so partial failures do not crash the page.

### Key files
- `src/components/SentimentPanel.tsx`
- `src/components/PredictionPanel.tsx`
- `src/types.ts`
- `src/index.css` (panel styles)

### Outcome
The UI now communicates all three PRD surface features: chart, sentiment + headlines, and directional prediction.

---

## Day 4 — Backend connection, loading states, and error handling

### Goal
Replace mock/static behavior with live FastAPI calls and make ticker changes feel reliable.

### What was done
1. Implemented `src/data/stockApi.ts` to call:
   - `GET /stock/{ticker}` (via `/api` proxy in local Vite)
   - `GET /news/{ticker}`
   - `GET /predict/{ticker}`
2. Configured Vite proxy so `/api` forwards to `http://127.0.0.1:8000` during development.
3. In `App.tsx`, on every ticker change:
   - reset loading/error state
   - fetch quote, sentiment, and prediction **in parallel**
   - cancel outdated responses if the user switches tickers quickly
4. Separated error channels (`error`, `sentimentError`, `predictionError`) so one failing endpoint does not blank the whole page.
5. Used `useTransition` for smoother quote updates while data refreshes.

### Key files
- `src/data/stockApi.ts`
- `src/App.tsx`
- `vite.config.ts`

### Outcome
Clicking a ticker triggers live data refresh only (no model retraining). Chart, news, and prediction update from the backend.

---

## Day 5 — UI polish, production API base, and deploy readiness

### Goal
Finalize look-and-feel and make the frontend ready for production (same-origin deploy with the API).

### What was done
1. Simplified typography to **Arial** (kept existing sizes).
2. Removed italics from UI text.
3. Changed page background to **plain white** (removed decorative gradients/noise).
4. Adjusted `VITE_API_BASE_URL` handling:
   - local default: `/api` (Vite proxy)
   - production Docker build: empty base URL for same-origin calls (`/stock`, `/news`, `/predict`)
5. Verified build path for containerized deploy (`npm run build` → static assets served by FastAPI on Render).

### Key files
- `src/index.css`
- `src/data/stockApi.ts`
- `src/components/PriceChart.tsx`
- `index.html` (removed external Google Fonts)

### Outcome
A clean, readable UI that works locally with the proxy and in production at  
https://signalforge-1m8z.onrender.com.

---

## Summary table

| Day | Focus | Main deliverable |
|---|---|---|
| 1 | Setup & layout | App shell + SignalForge branding |
| 2 | Chart dashboard | Watchlist + 14-day chart + quote summary |
| 3 | PRD panels | Sentiment (10 headlines) + Up/Down/Flat prediction UI |
| 4 | Live integration | API client, parallel fetch, loading/errors |
| 5 | Polish & production | Arial/white UI + same-origin API for deploy |

---

## How the finished frontend behaves (end state)

1. User selects a ticker.  
2. Frontend requests stock, news, and prediction from the backend.  
3. UI shows 14-day chart, sentiment + headlines, and 48h Up/Down/Flat.  
4. Model is **not** retrained; only inference results are displayed.
