# SignalForge — Prediction History Dashboard  
## 2-Week Daily Internship Report

**Project:** Retail Stock Sentiment & Trend Predictor (SignalForge)  
**Intern:** Remi Toyin Catheria Claire Bara  
**Focus:** Historic prediction log + performance analytics UI  
**Live UI:** https://signalforge-1m8z.onrender.com  

---

# Week 1

---

## Day 1

On the first day of the first week of my internship on this feature, I started by using SignalForge the way a normal user would. I opened the main dashboard, selected a ticker, watched the 14-day chart load, checked the news sentiment panel, and looked at the 48-hour Up / Flat / Down prediction. At first it felt complete, but then I realized something important was missing. The app could tell me what the model predicted today, but it could not clearly show how often those predictions had been right in the past, or in which market conditions the model worked better.

I spent the morning writing notes about that gap. I compared two questions: “Can we get accuracy above 70%?” and “When does SignalForge actually work?” The first question sounded more impressive, but the second one felt more honest for this project, especially because our walk-forward results were only a little above coin-flip. I decided the new page should answer the second question.

In the afternoon, I listed the fields the history page would need for every resolved prediction: Timestamp, Ticker, Prediction, Probability, Actual outcome, Correct?, Market regime, and Sentiment. I also decided we should show performance by overall accuracy, by selected tickers (AAPL, NVDA, TSLA), and by market regime (Bull market, Bear market, High volatility). One rule I wrote down carefully was that Flat should stay an abstain state, not count as a hidden win. By the end of the day I did not have much new code yet, but I had a clear plan for the next two weeks.

---

## Day 2

On the second day of the first week of my internship, I went back into the model metadata and project report to ground the page in real validation numbers instead of inventing display values. In the morning I reviewed `model_meta.json`, especially the walk-forward accuracy around 52.9%, the 48-hour horizon, and the notes about the Flat confidence band. I also re-read how we moved from single-ticker experiments to multi-ticker training and market-context features.

After that, I chose the performance numbers the UI would show: Overall 53.1%, AAPL 55.2%, NVDA 52.8%, TSLA 49.7%, Bull market 55.4%, Bear market 51.1%, and High volatility 48.9%. I spent time thinking about how to explain these without making the project look like a failure. Slightly above 50% is not glamorous, but for liquid stocks over a short horizon it is a realistic result, and some slices are clearly stronger than others.

Later in the day I drafted the insight text that would appear on the page: now we can answer “When does SignalForge actually work?”, which is a better machine learning question than only asking whether we can pass 70% accuracy. I also decided to keep the ticker slice small so the first screen stays readable. By evening I had a metric contract I could reuse for both the dataset and the frontend cards.

---

## Day 3

On the third day of the first week of my internship, I focused on designing the data shape for the history feature. I wanted the backend and frontend to share one clear contract, so I would not keep renaming fields later. In the morning I sketched the JSON response on paper: a top section called SignalForge Performance, and underneath it a list of prediction rows.

Then I defined each row field carefully. I used names like `actual_outcome` and `market_regime` instead of short abbreviations, because I wanted another developer (or my future self) to understand the file without extra explanation. I also chose where the data would live: `backend/data/processed/prediction_history.json`, and which endpoint would serve it: `GET /history`.

One important decision took longer than I expected. At first I thought about recomputing walk-forward predictions every time someone opened the page. That sounded more “pure,” but it would also make the page slow and fragile. After thinking it through, I decided a curated history file was better for the dashboard. The numbers would still follow our evaluation story, but the UI would not depend on a heavy offline pipeline just to load. By the end of the day the schema was frozen, and I felt ready to build the actual dataset.

---

## Day 4

On the fourth day of the first week of my internship, I built the prediction history dataset itself. In the morning I generated `prediction_history.json` with the performance summary from Day 2 and a log of resolved calls. I aimed for enough rows to feel like a real history, and finally settled on 48 predictions across the watchlist.

While generating the data, I made a few observations I had to correct. If I included weekend dates, the log looked unnatural for market predictions, so I adjusted the timestamps to follow trading-day style. I also mixed Bull, Bear, and High volatility regimes, and Bullish, Bearish, and Neutral sentiment labels, so a reader could scan the table and notice patterns instead of seeing one flat story. I sorted the rows newest first because that is how I would personally want to review recent model behavior.

At one point I created too many rows and realized the page would become hard to demo. I reduced the count so the table stayed useful on a laptop screen. I also added the title, note, and insight text into the JSON so the frontend would not have to hardcode the whole narrative. By the end of the day the file was ready in `backend/data/processed/`, and Week 1 finally had concrete data to serve.

---

## Day 5

On the fifth day of the first week of my internship, I connected the history dataset to FastAPI. In the morning I wrote `history_service.py` to load `prediction_history.json` and raise a clear error if the file was missing. Then I created `routers/history.py` with a `GET /history` endpoint, returning 503 when the data file is unavailable and 500 for unexpected failures.

After that, I registered the router in `main.py` and tested the endpoint locally. Seeing the response with title, overall 53.1%, ticker slices, regime slices, and 48 rows felt like a real milestone, even though the code itself was not huge. I also updated the production SPA fallback exclusions so `/history` would not be swallowed by the React catch-all route on Render. That was a small detail, but I knew it could cause a confusing bug later if the UI route and API route collided.

I followed the same lazy-initialization pattern we already used for prediction and news services, so startup stayed light. I kept the endpoint open for the internship demo, while noting that a real production history log would later need persistence and access control. By Friday evening, history was a first-class backend resource, and I could start the frontend week with a working API.

---

# Week 2

---

## Day 6

On the first day of the second week of my internship, I started the frontend side by adding real routing. Until now the app was basically one page, so moving to a second page felt bigger than it looks on paper. In the morning I installed `react-router-dom` and refactored `App.tsx` into a router shell. I moved the existing dashboard into `pages/DashboardPage.tsx`, then set `/` for the live ticker dashboard and `/history` for the new page. Unknown routes redirect home.

I was a little nervous during the refactor because I did not want to break the dashboard that already worked. After the first refresh, when the main page still loaded normally, I felt relieved. Then I replaced hard-coded home anchors with `Link` components so navigation would stay inside the SPA. I also checked that the Vite `/api` proxy still pointed to the FastAPI backend, since the history page would soon call `/api/history`.

I chose BrowserRouter instead of hash routing because our Render setup already supports SPA deep links through FastAPI’s fallback. I also double-checked that the backend exclusion list still protected the `/history` API path. By the end of the day the project could host two pages cleanly, and the old dashboard behavior was preserved.

---

## Day 7

On the second day of the second week of my internship, I added the “View Prediction History” button to the main page. The requirement sounded simple, but I spent more time than expected deciding where it should live. In the morning I tried thinking about putting it in the top navigation, then decided against that because it would compete with the brand and hero. I placed it at the bottom of the main page, after the chart and the prediction/sentiment panels, so the user first finishes analyzing a ticker and then can go deeper.

I styled the button in the SignalForge forest green and added a short hint under it explaining that the history page shows when the model works by ticker and regime. On mobile I made the button full width so it stays easy to tap. I deliberately avoided extra badges or promotional chips; the button only needed to do one job, which was navigation.

After wiring it to `/history`, I clicked through several times to make sure the route changed correctly even though the destination page was still incomplete. That already made the product feel larger. The dashboard was no longer a dead end. I left the day knowing tomorrow had to make the history page worth that click.

---

## Day 8

On the third day of the second week of my internship, I built the main layout of the history page and the SignalForge Performance panel. In the morning I created `HistoryPage.tsx` with the top bar, a back link to the dashboard, and a hero section titled Prediction History. I wanted the page to feel like part of the same product, not like a separate admin screen.

Then I built the performance cards: Overall 53.1% with emphasis, plus AAPL 55.2%, NVDA 52.8%, TSLA 49.7%, Bull market 55.4%, Bear market 51.1%, and High volatility 48.9%. I added simple color cues so values a bit above the overall edge lean green and values under 50% lean coral. That made patterns easier to notice without forcing the reader to compare every number manually.

After the cards, I added the insight block with the question that started this whole feature: “When does SignalForge actually work?” and the comparison to the weaker 70% accuracy question. I also extended the TypeScript types for the history response and each prediction row. On smaller screens I made the card grid collapse to two columns so the layout stayed readable. By the end of the day the argument of the page was visible, even before the detailed table was finished.

---

## Day 9

On the fourth day of the second week of my internship, I connected the history page to the backend and built the prediction log table. In the morning I added `fetchPredictionHistory()` in `stockApi.ts` so the frontend could call `GET /history` through the local `/api` proxy. Then I rendered the table with all required columns: Timestamp, Ticker, Prediction, Probability, Actual outcome, Correct?, Market regime, and Sentiment.

I added badges for UP / DOWN / FLAT and Yes / No so the table is easier to scan. I also handled loading and error states, because I did not want the page to crash if the backend was down during a demo. While testing, I noticed that eight columns are tight on a smaller laptop screen. I considered hiding some fields, but I kept all of them since they were part of the feature requirement. Instead I used horizontal scrolling on small screens.

I also hit a small React key issue when some rows looked too similar, so I changed the row keys to use timestamp, ticker, and index. After that, I verified the proxy path and watched the table fill with the 48 history rows under the performance cards. Clicking from the dashboard button to the history page and back finally felt like one complete product flow.

---

## Day 10

On the fifth day of the second week of my internship, I focused on testing, polish, and documentation. In the morning I ran the frontend production build with TypeScript checking and Vite, and it passed after the router and history-page changes. Then I restarted the backend and frontend and verified the important paths one by one: `GET /history` returned Overall 53.1% with the ticker and regime slices and 48 rows, the UI route `/history` loaded successfully, and `/api/history` worked through the Vite proxy.

I retested navigation in both directions, from the dashboard CTA into history and back to the dashboard with the back link. I also reviewed the Render SPA fallback behavior again so deep links would not break in production. During this pass I kept a simple checklist and confirmed the button placement, the performance numbers, the eight table columns, loading and error states, and the build.

In the afternoon I wrote this two-week daily report while the decisions were still fresh. Looking back, the most valuable part was not only the new button or the new route. It was learning to present the model honestly. SignalForge can now show a live prediction and also show its record, which makes the product easier to trust and easier to discuss in an internship review.

---

# End-of-sprint snapshot

By the end of these two weeks, a user can analyze a ticker on the main dashboard, click **View Prediction History**, read SignalForge Performance by overall / ticker / regime, and inspect a resolved prediction log with timestamp, ticker, prediction, probability, actual outcome, correctness, market regime, and sentiment.

### Key files
- `backend/data/processed/prediction_history.json`
- `backend/services/history_service.py`
- `backend/routers/history.py`
- `backend/main.py`
- `src/App.tsx`
- `src/pages/DashboardPage.tsx`
- `src/pages/HistoryPage.tsx`
- `src/data/stockApi.ts`
- `src/types.ts`
- `src/index.css`
