# SignalForge — Technical Project Report

**Project:** Retail Stock Sentiment & Trend Predictor (SignalForge)  
**Author:** Remi Toyin Catheria Claire Bara  
**Live demo:** https://signalforge-1m8z.onrender.com  
**Repository:** https://github.com/Catheria29/Internship  

---

## Section 1

### Paragraph I — Tools used

SignalForge is built as a full-stack machine-learning product rather than a standalone notebook. The frontend is a React single-page application written in TypeScript and bundled with Vite; charts are rendered with Recharts. The backend is a FastAPI application served by Uvicorn. Numerical and tabular work uses Pandas and NumPy. The directional classifier is an XGBoost model (`XGBClassifier`) with scikit-learn metrics for evaluation and Joblib for model persistence. Local development uses a Python virtual environment and npm; production packaging uses a multi-stage Dockerfile that builds the UI and runs the API in one container. The application is deployed on Render from a GitHub Blueprint (`render.yaml`). Supporting libraries include python-dotenv for secrets, Requests for HTTP calls, yfinance for market data, VADER for lightweight text sentiment, and (optionally, offline) Hugging Face Transformers / FinBERT for richer headline scoring during research and data preparation.

### Paragraph II — APIs used

Three external data sources power live requests. **yfinance** supplies OHLCV (open, high, low, close, volume) bars for each watchlist ticker and for market benchmarks (SPY, QQQ, and the VIX index via `^VIX`). **Alpha Vantage** (`NEWS_SENTIMENT`) provides recent financial news for a ticker, including article titles, timestamps, URLs, and vendor sentiment scores used in the live news panel and as sentiment features at prediction time. **NewsAPI** is used as an optional fallback when Alpha Vantage is rate-limited or unavailable, alongside other fallbacks (cached headlines and yfinance news where applicable). Internally, the product exposes its own REST API: `GET /stock/{ticker}` for price history, `GET /news/{ticker}` for aggregate Bullish/Bearish/Neutral sentiment plus the latest ten headlines, `GET /predict/{ticker}` for the 48-hour Up/Down/Flat decision, and `GET /health` for liveness checks. In local development the Vite server proxies `/api/*` to the FastAPI process; in production the UI and API share the same Render origin.

### Paragraph III — Dataset features (time range, meaning, and how obtained)

**Training / evaluation window.** Model training and walk-forward validation use labeled trading days from roughly **2010-10-22 through 2026-07-14** (configured calendar window **2010-09-12 → 2026-07-20**). After indicator warmup and the need for two future sessions to form a 48-hour target, the usable labeled span is slightly shorter than the raw price history. The final training matrix is **multi-ticker** (AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA, JPM, V, XOM), on the order of **~39,000** feature rows.

**Price and volume (from yfinance OHLCV).**  
- `Open`, `High`, `Low`, `Close`, `Volume` — raw daily market bar for the ticker.

**Trend and momentum technicals (computed from OHLCV).**  
- `SMA_20` — 20-day simple moving average of close (trend level).  
- `EMA_20`, `EMA_12`, `EMA_26` — exponential moving averages (short/medium trend).  
- `MACD`, `MACD_signal`, `MACD_hist` — MACD line (EMA12−EMA26), signal line, and histogram (momentum / trend turns).  
- `RSI_14` — 14-period relative strength index (overbought/oversold pressure).  
- `ROC_10` — 10-day rate of change of close (medium-horizon momentum).  
- `BB_upper`, `BB_lower`, `BB_width` — Bollinger Bands around SMA20 ± 2σ and band width (volatility envelope).  
- `ATR_14` — 14-day average true range (typical daily range / volatility).  
- `Volume_MA20`, `Volume_Ratio` / `Volume_Spike` — 20-day average volume and today’s volume relative to that average (participation / unusual volume).

**Lag and short-horizon return features (computed from OHLCV).**  
- `Return_lag_{1,2,3,5,10}` — percentage close-to-close change over 1–10 days.  
- `Volume_lag_{1,2,3,5,10}` — percentage volume change over the same lags.  
- `Close_change_5d`, `Close_change_10d` — 5- and 10-day close returns.  
- `Volatility_10` — rolling 10-day standard deviation of daily returns.

**Market-context features (from yfinance on SPY, QQQ, VIX, then merged by date).**  
- `SPY_Return_{1,5,10}d`, `QQQ_Return_{1,5}d` — benchmark index returns.  
- `VIX_Close`, `VIX_Change_{1,5}d` — implied-volatility regime level and changes.  
- `Rel_Return_{1,5,10}d` — ticker return minus SPY return over the same horizon (stock vs market).

**News sentiment features (offline historical corpora + live Alpha scores).**  
Offline training sentiment was built from Apple headline CSV data, Hugging Face Tech-Stocks-News / stock-news-sentiment extracts, and a partial FNSPID filter, aggregated to **daily ticker-level** statistics. Live inference primarily uses Alpha Vantage article scores (with VADER available as a lightweight scorer; FinBERT was used in offline experiments).  
- `avg_sentiment_vader` — mean polarity (VADER or equivalent) for the day.  
- `avg_sentiment_FinBert` — mean FinBERT-style or Alpha-aligned score for the day (in live mode often aligned with Alpha’s score).  
- `sentiment_std` — dispersion of article scores that day.  
- `positive_ratio`, `negative_ratio` — share of upbeat / downbeat articles.  
- `article_count` — number of articles contributing to the day.

**Target used for training.**  
- Forward **2 trading-session** return (`Forward_2d_Return`).  
- Binary label: **Up** if that return is positive, else **Down**.  
- The deployed boost configuration also emphasized days with **|2-day return| ≥ 1%** during training.  
- **Flat** is not a training class; it is assigned at inference when model confidence is near 50/50.

### Paragraph IV — Full walkthrough: what happens when a user selects a ticker

When a user picks a symbol from the watchlist (for example NVDA), the React app updates its `symbol` state. A `useEffect` hook then fires three parallel HTTP requests to the backend: stock quote/history, news sentiment, and prediction. No retraining occurs at any point in this path; the server loads the already-saved `xgboost_model.pkl` once and only runs inference.

For the chart and quote panel, the UI calls `GET /stock/{ticker}`. The stock service downloads recent OHLCV via yfinance (the prediction path uses up to about two years of history so indicators can warm up). The UI keeps the **last 14 trading days** for the Recharts price series and computes display fields such as latest close, 14-day change, high/low, and average volume.

For the sentiment panel, the UI calls `GET /news/{ticker}`. The news stack requests Alpha Vantage `NEWS_SENTIMENT` for that ticker. If Alpha is rate-limited or empty, fallbacks try cached headlines, NewsAPI queries, and other best-effort sources. The response includes an aggregate **Bullish / Bearish / Neutral** label, an aggregate score, and up to **ten** recent headlines (title, source, time, score). Those values populate the sentiment UI.

For the prediction panel, the UI calls `GET /predict/{ticker}`. The prediction service builds a full feature frame for that ticker: technical indicators and lags from OHLCV, market-context features from SPY/QQQ/VIX, and sentiment columns merged from the live news bundle (forward-filled where needed so the latest bar is not left empty). Although many historical rows are computed, **only the latest complete feature row** is passed into XGBoost. The model outputs `P(up)`. If `|P(up) − 0.5|` is below the configured flat confidence band (about **0.08** in the deployed meta), the UI shows **FLAT**; otherwise it shows **UP** or **DOWN** with a confidence percentage. The three panels then render independently as each request resolves, so a news API failure does not block the chart, and vice versa.

---

## Section 2 — Experimental overview

This section documents the main modeling approaches we implemented, the metrics we measured, and why overall accuracy remained modest (far below a 70% “always correct” goal).

### Evaluation protocol (common to experiments)

Unless noted otherwise, validation used **yearly walk-forward** testing: for each test year, the model trained on up to the previous **eight** years of in-window data, then predicted that year. Metrics reported are pooled out-of-time accuracy and ROC AUC. The business baseline is a **50% coin-flip**; a secondary reference is the majority-class rate on the test pool. Inference also supports **selective prediction**: abstain (Flat) when `|P(up)−0.5|` is small, and measure accuracy only on days that receive an Up/Down call.

### Approach 1 — Binary 48h Up/Down on recent data (early PRD baseline)

**What we did.** Train XGBoost to predict whether the close rises over the next two trading sessions. Flat was deferred to inference via a confidence band so the UI could still show three states while validation stayed a fair binary comparison to 50%.

**Result.** On a **2018+** chronological holdout, accuracy reached about **56.3%**, clearing the PRD “beat coin-flip” bar.

**Why this was not the final story.** Restricting to recent years inflated accuracy relative to a long multi-regime history. When the required full window (2010–2026) was used with a simple split, performance dropped, showing sensitivity to market regime change.

### Approach 2 — Full calendar window with walk-forward (AAPL-first)

**What we did.** Expand training to **2010-09-12 → 2026-07-20** and replace optimistic single splits with yearly walk-forward validation.

**Result.** Walk-forward accuracy about **50.5%** (later ~**50.8%** after injecting dense AAPL news). Still above 50%, but only barely.

**Why gains were small.** Over more than a decade, bull/bear regimes, rate cycles, and COVID-era dynamics change the relationship between technicals and short-horizon direction. A single shallow tree model averages conflicting patterns, so out-of-time edge shrinks toward chance.

### Approach 3 — Richer historical news (reduce zero sentiment)

**What we did.** Inject offline Apple news (~2016–2024), then multi-ticker news from Hugging Face Tech-Stocks-News, stock-news-sentiment labels, and a partial FNSPID stream. Aggregate to daily sentiment features and rebuild a **10-ticker** feature matrix.

**Result.** Non-zero sentiment days rose from roughly **~29%** (AAPL-only, sparse) toward about **41%** overall (AAPL ~**61%**). Multi-ticker walk-forward accuracy moved to about **52.65%**. Sentiment feature importance became meaningful (~13–15% total gain share in tree importance).

**Why accuracy did not jump.** Filling missing sentiment removes a data defect but does not create a strong causal signal for 48-hour direction. Many days still have weak or conflicting headlines; financial news is often priced in quickly; and liquid mega-cap moves are dominated by market beta rather than idiosyncratic headline tone.

### Approach 4 — Market-context features (SPY / QQQ / VIX / relative returns)

**What we did.** Add benchmark returns, VIX level/changes, and stock-minus-SPY relative returns so the model could separate “stock up because market up” from idiosyncratic moves.

**Result.** Always-call accuracy with market features alone was about **51.5%** on absolute targets—slightly **worse** than the prior multi-ticker baseline in some runs. Relative (vs-SPY) targets alone were about **50.4–50.9%**.

**Why they failed to unlock high accuracy.** Short-horizon relative performance is also noisy. Adding correlated market inputs can increase dimensionality without adding stable predictive structure; walk-forward AUC stayed near **0.50**, meaning ranking quality did not improve.

### Approach 5 — Magnitude filters and vs-SPY targets

**What we did.** Train only on days with larger moves (`|2-day return| ≥ 1%`, also tested 2% and 3%) and/or redefine the label as beating SPY over two sessions.

**Result.** Best always-call configuration was **absolute direction + 1% magnitude filter**: about **52.9%** accuracy (AUC ~**0.50**). Stricter 2–3% filters and deeper XGBoost variants underperformed (~50.7–51.9%). Per-ticker separate models pooled to about **50.0%**.

**Why not transformative.** Filtering to larger moves removes some label noise but shrinks sample size and still leaves a hard classification problem. Deeper models overfit walk-forward folds. Per-ticker models lack enough clean signal per name to beat a pooled learner.

### Approach 6 — Real FinBERT scoring (offline)

**What we did.** Score thousands of recent unique headlines with FinBERT so `avg_sentiment_FinBert` was no longer a duplicate of VADER, then rebuild daily sentiment and retrain.

**Result.** Thousands of days differed between VADER and FinBERT aggregates, but walk-forward accuracy remained ~**52.9%**—no material lift.

**Why.** For this horizon and feature set, swapping one noisy text encoder for another does not overcome the fundamental unpredictability of next-two-session direction. Live production also uses Alpha’s scores for slim deploy (no Torch), so online and offline sentiment pipelines are not identical.

### Approach 7 — Confidence-gated selective prediction (path toward “70%”)

**What we did.** Sweep Flat bands on walk-forward probabilities: only call Up/Down when `|P(up)−0.5|` exceeds a threshold; report accuracy on calls and coverage.

**Result.** Always-call accuracy stayed ~**52–53%**. Selective accuracy rose into the **low-to-mid 60s** (peak examples ~**64%** at ~5% coverage, ~**61%** at ~1% coverage depending on sweep). **No operating point reached 70%** at meaningful coverage. Deployed Flat band settled around **0.08**.

**Why 70% overall failed.** Model probabilities are poorly calibrated and rarely extreme (limited “edge”). Abstaining removes uncertain days and helps a little, but the remaining calls are not reliably correct at high rate. An AUC near 0.5 implies the score cannot separate winners from losers well enough to support a high-accuracy selective policy.

### Summary of experimental conclusions

| Stage | Always-call accuracy (approx.) | Notes |
|---|---|---|
| Early 2018+ holdout | 56.3% | Optimistic window |
| Full-window walk-forward (AAPL) | 50.5–50.8% | Regime-honest |
| Multi-ticker + news | 52.7% | Better data coverage |
| Best boost (abs + 1% move + market feats) | **~52.9%** | Final trained config |
| Selective high-confidence calls | **~60–64%** | Low coverage only |
| Target “70% on all days” | **Not achieved** | Not supported by AUC/edge |

**Root cause of limited accuracy.** Predicting liquid equities over ~48 hours is close to noise for tree models on public technicals and news aggregates. Improvements to data hygiene and features produced **real engineering progress** (multi-ticker coverage, deployable product, honest validation) but only **marginal predictive gains**. The correct product framing is therefore a **decision-support dashboard with a weak but validated edge and an explicit Flat/abstain state**, not a high-accuracy trading oracle.

---

## Appendix — Watchlist and live system

**Watchlist:** AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA, JPM, V, XOM.  

**Runtime behavior:** Selecting a ticker never retrains the model; it refreshes data and scores one latest feature vector.  

**Deployment:** Docker image on Render serving FastAPI + built React UI at https://signalforge-1m8z.onrender.com.
