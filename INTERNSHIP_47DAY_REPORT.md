# SignalForge — 47-Day Internship Daily Report (Detailed Expanded Edition)

**Project:** Retail Stock Sentiment & Trend Predictor (SignalForge)  
**Intern:** Remi Toyin Catheria Claire Bara  
**Program:** Third-year Computer Engineering internship  
**Live demo:** https://signalforge-1m8z.onrender.com  
**Repository:** https://github.com/Catheria29/Internship  

> Supervisor note: this journal is intentionally long. Each day includes what I studied, **where I studied it** (W3Schools, Coursera, Kaggle, YouTube, MDN, official docs, Investopedia, Hugging Face course, StatQuest, freeCodeCamp, Postman Learning Center, etc.), what I built, what failed, visualizations I made, algorithms I tried, and how I left the day. I started with minimal practical knowledge.

---

# Phase 1 — Orientation and foundation (Days 1–7)

---

## Day 1

On the first day of my internship, I arrived early and read the SignalForge assignment from start to finish without skimming. The project asked me to combine stock market data and financial news, train a short-horizon directional model, and present results in a web dashboard. I immediately opened a paper notebook and listed every term I could not explain confidently to a classmate: API, REST, JSON, OHLCV, FastAPI, React, Vite, XGBoost, ETL, EDA, CORS, Docker, walk-forward validation. That list was long enough to make me nervous, but it also gave me a study plan.

In the morning I studied on **W3Schools**, starting with Introduction to APIs, HTTP methods, and HTTP status codes. I took notes in my own words instead of copying sentences. Then I watched a beginner full-stack overview on **YouTube** (Traversy-style client/server explanation) and paused every few minutes to redraw the request/response cycle. I also skimmed Module 1 of the **Coursera** course *IBM What is Data Science?* to hear how professionals describe data products. After that I looked at public finance dashboards and wrote what a user expects in the first ten seconds: ticker identity, price movement, news mood, and a readable prediction.

Before lunch I created two files I kept for all 47 days: `learning-log.md` (tutorial titles + dates) and `questions-for-mentor.md`. My first mentor question was whether success meant beating the market or building an honest engineering pipeline. I also wrote a personal rule: I can be slow, but I cannot fake understanding.

In the afternoon I installed Python, Git, and Node. I revised Git basics on **W3Schools Git Tutorial** and the official Git documentation. I accidentally installed a package outside a virtual environment, noticed the mess, and wrote a sticky note: activate first. I sketched four architecture boxes—Data Sources, Backend, Model, Frontend—and drafted future pseudocode:

```text
select ticker -> fetch OHLCV -> fetch news -> score sentiment
-> build features -> model.predict -> render Up/Down/Flat
```

By evening I still had almost no feature code. I went home finishing W3Schools status-code examples until 200/400/404/500 felt familiar. I asked myself: What did I produce today? What is still confusing? What is tomorrow’s first task?

Later in the same day I made a structured study timetable: mornings for tutorials, afternoons for implementation attempts, evenings for reflection notes. I copied W3Schools examples into a scratch folder and retyped them from memory to force active recall. When I could not recall HTTP methods without looking, I repeated the page. I also searched “stock sentiment analysis project architecture” on Google Scholar and blog posts, not to copy code, but to see how others separated data collection, modeling, and UI. By night I had a beginner’s library of bookmarks and a clear admission: I was not behind because I studied basics—I was being responsible.

### Full day timeline (Day 1)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** W3Schools (API/HTTP/status codes), YouTube full-stack intro, Coursera IBM What is Data Science Module 1

**What I practiced / built:** I rewrote API definitions in my own words, sketched client/server arrows, and built a vocabulary deck of 20 terms with examples.

**Evening reflection:** I accepted that Day 1 success meant orientation, not commits. My ego wanted code; my internship needed a map.

---

## Day 2

On the second day of my internship, I dedicated the morning entirely to APIs as a concept. On **W3Schools** I completed HTTP request/response pages, JSON syntax exercises, and the JavaScript JSON parse/stringify examples. On **MDN Web Docs** I read “Working with JSON” and practiced nested objects. I used **Postman Learning Center** beginner lessons to send GET requests manually and inspect headers, bodies, and status codes.

I practiced reading payloads out loud:

```json
{
  "ticker": "AAPL",
  "latestPrice": 198.4,
  "history": [{"date": "2026-07-30", "close": 196.2}]
}
```

I asked what a frontend would render from each field. That habit later made TypeScript interfaces feel natural.

After lunch I compared external market/news APIs with the internal API I would eventually build. I made a two-column table: yfinance / Alpha Vantage / NewsAPI versus future `/stock`, `/news`, `/predict`. I finally understood SignalForge would both consume and produce APIs. I also watched a short **Coursera** clip from *Google IT Automation with Python* about breaking problems into functions, because I kept trying to learn everything simultaneously.

In the evening I drew a cleaner wireframe (brand bar, ticker dropdown, chart, sentiment card, prediction card) and wrote flashcards for endpoint, payload, path parameter, query parameter, and status code. I saved future curl commands even though the backend was not ready:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/stock/AAPL
```

I ended Day 2 tired but less scared of the word API.

I spent an extra hour on Postman creating an environment with fake base URLs and variables, because I wanted muscle memory for authorization headers before real keys arrived. On MDN I practiced `JSON.parse` errors intentionally to recognize malformed payloads. I wrote five “explain like I’m a first-year” explanations of REST resources and asked a classmate to tell me which ones were unclear. Their feedback made me rewrite two definitions. That social check became a habit whenever concepts felt slippery.

### Full day timeline (Day 2)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** W3Schools HTTP/JSON, MDN Working with JSON, Postman Learning Center beginner request labs

**What I practiced / built:** I sent manual GET requests, parsed nested JSON on paper, and made a consumer-vs-producer API table for SignalForge.

**Evening reflection:** The word API stopped being abstract. I could point to request, response, and status code in one breath.

---

## Day 3

On the third day of my internship, I focused on Python environment discipline and package management. I followed the official **Python venv documentation** and a **Real Python** article on virtual environments. I practiced until the commands were automatic:

```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn pandas requests python-dotenv yfinance
pip freeze > requirements.txt
```

I compared `pip list` inside and outside the venv and saved screenshots in my learning folder. From **W3Schools Python** I revised modules, packages, and file I/O. From **GitHub Docs** I learned ignore-file patterns and drafted `.gitignore` for `.env`, `__pycache__/`, `node_modules/`, and model caches.

In the afternoon I wrote my first yfinance download script after reading the library docs and studying a **Kaggle** notebook that pulled stock prices for EDA. Real AAPL rows appeared in my terminal and motivated me immediately. Then `print(data.columns)` showed a MultiIndex and confused me. I did not fake confidence; I logged it as tomorrow’s debugging quest. I finished the night on a **freeCodeCamp** pandas section about selecting columns and `reset_index()`.

Before sleep I created `.env.example` notes with fake key names so I would remember required secrets without committing real credentials. Day 3 ended with a clean environment and a healthy fear of silent configuration mistakes.

In a second pass through environment setup, I created two venvs on purpose—one clean, one dirty—with different package sets, then deleted the dirty one. I wanted to feel the cost of contamination. I also initialized a tiny throwaway Git repo and practiced `status`, `diff`, `add`, and `commit` with deliberately bad and then better commit messages. The W3Schools Git pages were simple, but repetition made them automatic. Automatic basics are what free mental space for harder bugs later.

### Full day timeline (Day 3)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Python venv docs, Real Python virtualenv guide, W3Schools Python modules, GitHub Docs gitignore, freeCodeCamp pandas intro

**What I practiced / built:** I created `.venv`, compared `pip list` inside/outside it, wrote `.gitignore`, and downloaded first AAPL rows with yfinance.

**Evening reflection:** Environment hygiene felt boring and then became non-negotiable after my global install mistake.

---

## Day 4

On the fourth day of my internship, I treated exploratory data analysis as a full academic day. I completed lessons in the **Kaggle** courses *Pandas* and *Data Visualization*. I watched **StatQuest** videos on histograms and distributions. I also skimmed a **Coursera** data-analysis week on descriptive statistics for vocabulary reinforcement.

In Jupyter I forbade modeling. I only explored:

```python
df["Return"] = df["Close"].pct_change()
df["Return"].hist(bins=50)
df["Close"].plot(title="AAPL Close")
sns.boxplot(x=df["Return"])
```

Using **Matplotlib** and **Seaborn** (from Kaggle examples), I plotted price, volume, rolling volatility, and a correlation heatmap of lagged returns. The return distribution sat near zero with heavy tails. That single visual destroyed my fantasy of easy high accuracy. Crash-day outliers in the boxplot later helped me understand why magnitude filters are tempting.

I fought pandas SettingWithCopy warnings and datetime parsing errors for nearly an hour using Stack Overflow and official docs. By evening I exported figures into `eda_plots/` and wrote a hard conclusion: short-horizon returns look close to noise, so any later 80% claim would require extraordinary validation evidence.

After the first plots, I rebuilt the same EDA in a second notebook from scratch without copy-paste, using only my notes from Kaggle courses. I timed myself. The second pass was cleaner and included titled axes, legends, and saved PNGs with readable filenames like `aapl_returns_hist.png`. I also wrote a short paragraph under each figure answering “what decision does this plot change?” If a plot changed no decision, I discarded it. That rule later kept presentation slides from becoming decoration dumps.

### Full day timeline (Day 4)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.

On this EDA day the afternoon verification meant exporting every figure with a decision caption, not only generating charts.


**Where I learned today:** Kaggle Pandas + Data Visualization courses, StatQuest histograms, Coursera descriptive stats refresh, Matplotlib/Seaborn docs

**What I practiced / built:** I plotted returns histograms, boxplots, rolling volatility, and lagged-return heatmaps; exported figures to `eda_plots/`.

**Evening reflection:** Heavy-tailed near-zero returns changed my accuracy expectations permanently.

---

## Day 5

On the fifth day of my internship, I studied ETL until I could teach it. I watched a **Coursera** data-engineering explainer on Extract-Transform-Load and read conceptual pipeline pages (including high-level cloud ETL overviews) to understand batch versus serving paths. I rewrote ETL for SignalForge in my notebook: extract prices/news, transform into indicators and daily sentiment, load into `features.csv` and API responses.

I created the repository spine (`routers/`, `services/`, `ml/`, `data/raw/`, `data/processed/`, frontend folder) and wrote one-responsibility notes under each. I learned tidy-data ideas from Hadley Wickham’s tidy data summary and a **Kaggle Data Cleaning** notebook. I also read a short summary of ideas from *Designing Data-Intensive Applications* about separating write/read paths, which later matched offline train / online infer.

Evening work was risk listing: missing news days, indicator warmup NaNs, duplicate timestamps, leakage. Day 5 produced almost no model code and a lot of durable structure.

I created a one-page ETL checklist with acceptance criteria: raw data immutable, processed data reproducible, schema documented, null policy explicit. I pinned it above my desk. Then I walked my empty folders and spoke aloud what each would contain in two weeks. It felt theatrical, but it exposed gaps—like where evaluation reports would live—before code entropy set in. Coursera’s pipeline language finally mapped onto my disk layout.

### Full day timeline (Day 5)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Coursera ETL conceptual lecture, Kaggle Data Cleaning, tidy data summary, data-intensive systems summary notes

**What I practiced / built:** I mapped Extract/Transform/Load onto SignalForge folders and listed defect risks before coding features.

**Evening reflection:** I finally believed that most ML work is pipeline work.

---

## Day 6

On the sixth day of my internship, I learned FastAPI from the **official FastAPI tutorial** and a **TestDriven.io** intro. I revised Python decorators on **W3Schools** because `@app.get` confused me at first. Sandbox app:

```python
from fastapi import FastAPI
app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}
```

I ran Uvicorn, opened `/docs`, and treated Swagger as a lab instrument. I caused errors on purpose. Then I created placeholder SignalForge routes returning fake JSON for `/stock/{ticker}` and `/news/{company}`. I completed FastAPI’s query-parameter section anticipating future date filters.

Late day I read **MDN CORS** and FastAPI CORSMiddleware docs, then wrote a bright warning: frontend `:5173` + backend `:8000` will break in browsers without proxy or middleware. That warning saved integration week.

I extended the FastAPI sandbox with path validation and intentional 404s, then read the returned JSON error bodies carefully. I compared them with W3Schools HTTP error explanations. I also wrote a tiny client script using `requests.get` to call my own `/health` endpoint, closing the loop between “I am the server” and “I am the client.” That double identity is the heart of full-stack work and had been only theoretical in class.

### Full day timeline (Day 6)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Official FastAPI tutorial, TestDriven.io FastAPI intro, W3Schools decorators, MDN CORS

**What I practiced / built:** I built `/health` and `/hello/{name}`, broke them on purpose, then added placeholder SignalForge routers.

**Evening reflection:** Swagger `/docs` made backend learning feel interactive instead of theoretical.

---

## Day 7

On the seventh day of my internship, I designed architecture instead of rushing features. I redrew External APIs → Services → Routers → Frontend, plus offline training producing `xgboost_model.pkl`. I listed risks bluntly: secret leaks, rate limits, leakage, oversized models, overclaiming accuracy. I built a staged plan: data, features, model, serve, UI, connect, deploy.

I reviewed my Day-1 glossary; half the scare words now had workable definitions. Remaining fears: boosting math and React state. I bookmarked **Coursera** Andrew Ng intuition videos and a React beginner path (**W3Schools React** + official React docs + freeCodeCamp). I exported a one-page architecture sketch for mentor conversations. End of week one: junior, but oriented.

I ended week one by presenting my architecture sketch to an empty room as practice. I forced myself to explain every arrow in under ten minutes. Whenever I said “and then magic happens,” I stopped and replaced magic with a named component. The exercise revealed that “model” was still a black box in my speech. That honesty scheduled Phase 3 learning more effectively than optimism would have.

### Full day timeline (Day 7)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Architecture sketching practice, Coursera Andrew Ng intuition bookmarks, W3Schools React path preview

**What I practiced / built:** I produced a one-page system diagram and a staged weekly plan with explicit risks.

**Evening reflection:** Week one ended with orientation confidence, not feature completeness—and that was correct.

---


# Phase 2 — Data access and backend services (Days 8–16)

---

## Day 8

On the eighth day of my internship, I implemented the first production-shaped stock service after rereading yfinance docs and comparing two **Kaggle** stock-download notebooks. The MultiIndex issue returned and would have poisoned JSON responses:

```python
data.columns = data.columns.get_level_values(0)
data = data.reset_index()[["Date","Open","High","Low","Close","Volume"]].dropna()
```

I exposed `GET /stock/{ticker}` via a FastAPI router and tested in `/docs`. I wrote a checklist: valid ticker, invalid ticker, exact columns, no MultiIndex, acceptable latency. I learned HTTPException patterns from FastAPI docs because raw exceptions are bad client UX. I roughly timed calls with `time.time()` after a Real Python timing article. By evening my backend fetched live OHLCV.

I wrote automated-feeling manual tests in a markdown checklist and executed them after every stock-service change. I also saved sample `/stock/AAPL` responses to disk and opened them in a formatter to inspect date formats. When timestamps looked wrong, I fixed conversion before the frontend existed. That “contract first” instinct came from Postman lessons earlier in the week and saved integration pain.

### Full day timeline (Day 8)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** yfinance docs, Kaggle stock-download notebooks, FastAPI HTTPException docs, Real Python timing tips

**What I practiced / built:** I implemented `StockService`, flattened MultiIndex columns, exposed `/stock/{ticker}`, and made a 5-point endpoint checklist.

**Evening reflection:** First live OHLCV response made the internship feel real.

---

## Day 9

On the ninth day of my internship, I entered news-provider reality using Alpha Vantage and NewsAPI official documentation plus a Towards Data Science ingestion article. I stored secrets with python-dotenv (Real Python tutorial). A trailing space in `ALPHA_VANTAGE_KEY` wasted an hour until `repr(os.getenv(...))` exposed it.

Different JSON shapes (`articles` vs `feed`) forced separate parsers. Free-tier limits (426, rate notes) appeared quickly. I saved successful/failed response fixtures and a mini Postman collection. I revisited **W3Schools HTTP messages** because status codes now had emotional weight, not only exam weight.

I created a secrets hygiene drill: put a fake key in `.env`, print it in code, then ensure `.gitignore` blocked it, then run `git status` to confirm. I repeated the trailing-space bug on purpose once more and caught it faster. News API learning was not only endpoints—it was operational caution. I logged each provider’s quota behavior because demos die when quotas die.

### Full day timeline (Day 9)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Alpha Vantage docs, NewsAPI docs, Real Python dotenv, W3Schools HTTP messages, Towards Data Science news-ingest article

**What I practiced / built:** I configured `.env`, debugged trailing-space key bugs with `repr`, parsed `articles` vs `feed`, and saved Postman fixtures.

**Evening reflection:** Vendor APIs taught me that documentation and rate limits are part of the product.

---

## Day 10

On the tenth day of my internship, I studied sentiment analysis as a student before acting like a developer. I completed a **Coursera** NLP module on polarity and a hands-on **Kaggle** VADER notebook. Implementation:

```python
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
score = SentimentIntensityAnalyzer().polarity_scores(text)["compound"]
```

Then I studied FinBERT through the **Hugging Face course** and a financial-sentiment Kaggle notebook. Downloads were heavy/slow. I compared VADER vs FinBERT on identical headlines and logged disagreements. Architecture note: FinBERT may remain offline; live serving may need lighter scores. I also read Hugging Face pipeline chapter warnings about large model downloads on shared machines.

I built a tiny evaluation sheet for sentiment scorers: speed, setup cost, interpretability, and deploy weight. VADER won speed/deploy; FinBERT won domain nuance and lost deploy simplicity. Writing tradeoffs in a table prevented me from “falling in love” with the heavier model. Hugging Face course examples were exciting; production constraints were sobering. Both mattered.

### Full day timeline (Day 10)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Coursera NLP sentiment module, Kaggle VADER notebook, Hugging Face course pipelines, financial sentiment Kaggle notebook

**What I practiced / built:** I scored headlines with VADER and FinBERT, compared disagreements, and drafted offline-vs-online scoring policy.

**Evening reflection:** Heavy models can be research tools without being production defaults.

---

## Day 11

On the eleventh day of my internship, I converted article scores into daily ML features using pandas groupby patterns from the **Kaggle Pandas** course:

```python
daily = df.groupby("date").agg(
    avg_sentiment_vader=("sentiment_vader","mean"),
    avg_sentiment_FinBert=("finBert_score","mean"),
    sentiment_std=("finBert_score","std"),
    positive_ratio=("positive","mean"),
    negative_ratio=("negative","mean"),
    article_count=("title","count"),
).reset_index()
```

I fixed timezone/date bugs via docs/Stack Overflow. I visualized daily sentiment versus price with Matplotlib; often they did not move together. I also made a Seaborn heatmap of sentiment features against next-day direction—weak correlation, an early warning that text would not magically solve 48-hour prediction.

I recomputed daily aggregates twice with different timestamp normalizations to ensure stability. Then I built a small Streamlit-free notebook dashboard with three charts: article counts over time, average sentiment over time, and null ratio over time. It was rough, but it was my first monitoring instinct. Kaggle visualization courses made that instinct possible.

### Full day timeline (Day 11)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Kaggle Pandas groupby lessons, pandas user guide aggregations, Seaborn heatmap patterns

**What I practiced / built:** I built daily sentiment aggregates, fixed NaN std on single-article days, and plotted sentiment vs price and vs next-day direction.

**Evening reflection:** Weak sentiment-direction correlation was an early honest signal.

---

## Day 12

On the twelfth day of my internship, I learned technical indicators from **Investopedia** explainers and implemented them while cross-checking a **Kaggle** technical-analysis notebook. Inside `FeatureService` I coded SMA/EMA/MACD/RSI/Bollinger/ATR. I printed the first 25 rows and confirmed warmup emptiness is correctness, not failure. I plotted price versus SMA_20 as a sanity visualization. RSI formula disagreements online cost hours; I validated against an external calculator before trusting the feature.

I created a unit-like notebook that asserts indicator columns exist and that the first valid SMA_20 appears only after 20 bars. Those asserts became documentation. I also read one more Investopedia page on MACD signal line interpretation and wrote a plain-English meaning next to the code. If I could not explain a feature, I did not deserve to train on it.

### Full day timeline (Day 12)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Investopedia SMA/EMA/MACD/RSI/Bollinger/ATR pages, Kaggle technical-analysis notebooks

**What I practiced / built:** I coded `FeatureService`, validated RSI against an external calculator, and plotted price vs SMA_20 for sanity.

**Evening reflection:** Warmup NaNs stopped looking like bugs and started looking like mathematics.

---

## Day 13

On the thirteenth day of my internship, I merged stock and sentiment tables. I used **W3Schools SQL JOIN** pages for left-join intuition and pandas merging docs for implementation. Date alignment bugs dominated. For debugging I temporarily used `indicator=True` (Kaggle Q&A tip), then removed it from production code. I plotted null counts by column as a data-quality bar chart. Latency checks showed news dominated stock download time, shaping later API design.

I produced a merge QA report: matched rows, left-only rows, right-only rows. The left-only mass confirmed sparse news. I experimented with forward-fill versus zero-fill and wrote the chosen policy in comments and README notes. W3Schools join pictures were surprisingly helpful for explaining the issue to non-pandas teammates in conversation.

### Full day timeline (Day 13)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** W3Schools SQL JOINs (conceptual), pandas merge docs, Kaggle join debugging tips

**What I practiced / built:** I merged stock/sentiment on dates, used `indicator=True` temporarily for unmatched keys, and charted null rates.

**Evening reflection:** Joins are where silent data death happens.

---

## Day 14

On the fourteenth day of my internship, I defined labels with leakage paranoia after **Coursera** ML guidance and Kaggle time-series leakage discussions. I even drew a cartoon of a model peeking at tomorrow’s close.

```python
df["Forward_2d_Return"] = df["Close"].shift(-2)/df["Close"] - 1
df["Target"] = (df["Forward_2d_Return"] > 0).astype(int)
```

I visualized class balance with a Seaborn countplot. Balance did not mean easy prediction. I wrote my standing rule: never celebrate a metric without naming the validation method.

I validated labels by manually checking five random dates in Excel/CSV: close today, close two sessions later, sign of return, target bit. Hand checks catch silent shift errors. I also plotted target balance by year to see whether some years were dominated by up-days. Coursera leakage warnings felt concrete after this manual audit.

### Full day timeline (Day 14)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Coursera leakage discussions, Kaggle time-series leakage threads, StatQuest classification intuition

**What I practiced / built:** I created Forward_2d targets, drew a leakage cartoon, and plotted class balance with Seaborn countplot.

**Evening reflection:** A wrong label would invalidate every later experiment.

---

## Day 15

On the fifteenth day of my internship, I hardened the processed dataset path. I inspected `describe()`, nulls, and date ranges, and saved distribution plots of RSI, MACD, and sentiment families into `eda_plots/` for presentations. I stayed AAPL-first for pipeline stability while listing the final ten-ticker watchlist. A reproducibility rerun drifted due to live news, teaching me to prefer cached historical corpora for training.

I created a data dictionary markdown file listing every training column, source, and null policy. Then I asked a peer to read three definitions and quiz me. Where I stumbled, I rewrote the dictionary. This was soft-skill engineering with hard consequences for model trust.

### Full day timeline (Day 15)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Kaggle visualization distribution lessons, pandas profiling-style manual QA patterns

**What I practiced / built:** I saved feature distribution plots, checked reproducibility drift from live news, and locked AAPL-first pipeline stability.

**Evening reflection:** Cached corpora beat live API randomness for training honesty.

---

## Day 16

On the sixteenth day of my internship, I cleaned API boundaries and backend structure. Dates became ISO strings; routers returned JSON records; invalid tickers became HTTP errors. I reread FastAPI “bigger applications” docs and compared router/service separation with a high-level NestJS controllers article to reinforce the pattern across stacks. I charted rough latencies in a notebook. Phase 2 ended with a coherent backend and a README based only on commands that worked on my machine.

I refactored one messy service function into smaller helpers and wrote before/after latency notes. I also added a `/health` check used by my own scripts before running longer tests. Phase 2 closed with fewer mysteries in the backend tree and more discipline in README commands.

### Full day timeline (Day 16)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** FastAPI bigger-applications docs, cross-stack controller/service comparisons

**What I practiced / built:** I JSON-serialized dates, cleaned router registration, and charted endpoint latencies.

**Evening reflection:** Phase 2 ended with structure I trusted enough to invite ML into.

---


# Phase 3 — Machine learning core (Days 17–27)

---

## Day 17

On the seventeenth day of my internship, I rebuilt machine-learning foundations before trusting any library defaults. I restarted **Coursera** *Machine Learning* (Andrew Ng) videos on classification and regularization. I watched **StatQuest** on confusion matrices, precision/recall, and ROC curves until I could teach them back. I completed **Kaggle** *Intro to Machine Learning* lessons on underfitting/overfitting and studied **Google’s Machine Learning Crash Course** metric pages.

I practiced confusion matrices first on paper, then in code:

```python
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, classification_report, roc_auc_score
cm = confusion_matrix(y_true, y_pred)
ConfusionMatrixDisplay(cm, display_labels=["Down","Up"]).plot()
print(classification_report(y_true, y_pred))
```

I built a study table of algorithms I planned to try: Logistic Regression, Decision Tree, Random Forest, SVM, k-NN, Naive Bayes, Histogram Gradient Boosting, and XGBoost. Evening rule: a metric without a validation method is vanity.

I built a metrics cheatsheet with one toy confusion matrix where I forced false positives high and wrote what that would mean for a trading user. StatQuest’s visual style helped, but the trading interpretation had to be mine. I also scheduled the bake-off day on my calendar so algorithm exploration would be systematic, not impulsive.

### Full day timeline (Day 17)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.

On this metrics day I included a hand-computed confusion matrix photo in my notes beside the sklearn output.


**Where I learned today:** Coursera Andrew Ng classification, StatQuest confusion matrix/ROC, Kaggle Intro to ML, Google ML Crash Course metrics, scikit-learn metrics docs

**What I practiced / built:** I computed confusion matrices by hand and with `ConfusionMatrixDisplay`, and built an algorithm candidate list for bake-off week.

**Evening reflection:** Metrics literacy became more important than model fashion.

---

## Day 18

On the eighteenth day of my internship, I trained my first XGBoost model after reading the XGBoost parameter guide and a **Kaggle** “Getting Started with XGBoost” notebook. I leaked date columns into X, retained NaNs, and broke training twice before it worked. I saved `xgboost_model.pkl`, plotted feature importance, and rendered a confusion matrix on a flawed split that looked deceptively acceptable. I immediately created `validation_todo.md`: replace random split with walk-forward tomorrow. I also exported feature importance to CSV for non-code communication.

I tried a shallow Decision Tree the same afternoon as a sanity baseline using scikit-learn docs. It overfit obviously on the random split. Seeing a tree with perfect training score and weak meaning prepared me emotionally for the next day’s walk-forward humility. Kaggle notebooks made the API easy; judgment remained the hard part.

### Full day timeline (Day 18)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** XGBoost parameter guides, Kaggle XGBoost getting-started notebook

**What I practiced / built:** I trained/saved first XGBClassifier, plotted feature importance, exported importance CSV, and rendered a first confusion matrix.

**Evening reflection:** I separated ‘pickle exists’ from ‘validation is honest’.

---

## Day 19

On the nineteenth day of my internship, I implemented walk-forward validation using forecasting blog guidance and Kaggle threads on financial leakage. Honest accuracy collapsed toward coin-flip versus shuffled splits. I pinned a “vanity vs honesty” score table in my notes. I generated year-by-year accuracy bar charts and fold-wise confusion matrices; false-positive/false-negative balance changed across years—early evidence of regime effects. Embarrassment first, gratitude second.

I automated fold metric collection into a CSV and plotted it. One fold looked oddly strong; I investigated and found a date filter bug. Fixing it lowered the score and raised trust. That is the kind of “worse number, better science” moment I wanted my supervisor to know happened.

### Full day timeline (Day 19)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Time-series validation blogs, Kaggle financial leakage discussions

**What I practiced / built:** I coded walk-forward folds, compared vanity vs honest scores, and produced fold-wise confusion matrices/year bar plots.

**Evening reflection:** Regime instability became visible in pictures, not only numbers.

---

## Day 20

On the twentieth day of my internship, I expanded the calendar window and accepted multi-regime difficulty. I reread Andrew Ng error-analysis advice and Google ML Crash Course validation material. Performance dropped again versus short modern windows. Instead of only adding trees, I reframed UX: Flat means abstain under uncertainty. I drafted Flat tooltip copy after reading uncertainty-messaging heuristics and plotted ugly-but-honest cumulative correctness curves.

I wrote three versions of Flat tooltip text and picked the least misleading one. I also created a slide draft titled “Why 56% on a short window can be a lie.” Google ML Crash Course validation ideas were the backbone of that slide.

### Full day timeline (Day 20)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Andrew Ng error analysis, Google ML Crash Course validation, UX uncertainty-message notes

**What I practiced / built:** I expanded date windows, drafted Flat abstain UX, and plotted cumulative correctness curves.

**Evening reflection:** Product honesty started mattering as much as model choice.

---

## Day 21

On the twenty-first day of my internship, I repaired sparse sentiment with offline corpora using **Kaggle Data Cleaning** wrangling patterns. I documented corpus sources/licenses for ethics. Coverage improved; accuracy moved only modestly. My favorite figure of the day was a before/after bar chart of non-zero sentiment day percentages—engineering progress even when the leaderboard barely moves.

I tracked sentiment coverage by year after injection and highlighted remaining sparse regions. I did not pretend the corpus was perfect. Documenting holes was part of the deliverable. Kaggle cleaning lessons normalized that honesty.

### Full day timeline (Day 21)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Kaggle Data Cleaning, dataset license/source hygiene practices

**What I practiced / built:** I injected offline news corpora, charted before/after sentiment coverage, and documented sources.

**Evening reflection:** Data defect repair is mandatory even when accuracy barely moves.

---

## Day 22

On the twenty-second day of my internship, I scaled to ten tickers. Bugs multiplied. I added progress logs and intermediate saves, timed stages, and visualized row counts and null rates per ticker. One symbol’s sentiment sparsity jumped out of the null-rate table immediately. The matrix reached tens of thousands of rows; scope finally matched the product.

I parallelized nothing yet, but I optimized developer time with caches and progress bars. I also made a ticker readiness scorecard (rows, date span, sentiment density). That scorecard later influenced which symbols I trusted during demos.

### Full day timeline (Day 22)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Real Python logging/timing patterns, multi-dataframe hygiene checklists

**What I practiced / built:** I built ten-ticker matrices, visualized row counts/null rates per ticker, and checkpointed intermediates.

**Evening reflection:** Scale multiplies every unnoticed bug.

---

## Day 23

On the twenty-third day of my internship, I added SPY/QQQ/VIX context after Investopedia VIX reading and a Kaggle market-regime notebook. Relative returns made sense conceptually. Accuracy did not leap; some runs worsened. I plotted stock-versus-SPY return scatter plots to see dependence and annotated a VIX spike screenshot next to future “High volatility” regime definitions. Features must earn out-of-time value.

I tested a model with and without market features and recorded both confusion matrices side by side. The visual difference was small. The conceptual clarity of relative returns still justified keeping selected market columns for interpretation and regime narratives.

### Full day timeline (Day 23)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Investopedia VIX, Kaggle market-regime notebooks

**What I practiced / built:** I added SPY/QQQ/VIX/relative returns, scatter-plotted stock vs SPY, and annotated volatility-spike screenshots.

**Evening reflection:** More features are not automatically better out of time.

---

## Day 24

On the twenty-fourth day of my internship, I ran the biggest algorithm comparison day of the project. I refused to assume XGBoost was destiny. Using scikit-learn docs and Kaggle “compare many models” notebook patterns, I trained and evaluated under walk-forward discipline:

1. Logistic Regression  
2. Decision Tree Classifier  
3. Random Forest Classifier  
4. Linear SVM  
5. k-Nearest Neighbors  
6. Gaussian Naive Bayes  
7. Histogram-based Gradient Boosting  
8. XGBoost  

For each model I recorded accuracy, ROC AUC, training time, and a confusion matrix image. Logistic Regression was stable but weak. Deep trees overfit folds. SVM was slow and mediocre on this dataset. k-NN was sensitive and disappointing in noisy finance tabular space. Naive Bayes underperformed. Random Forest and HGB were the closest competitors to XGBoost, yet none produced a transformative jump. Across honest settings, always-call performance stayed around the low-to-mid 52% region.

I also tested magnitude filters (1%, 2%, 3%) and versus-SPY labels. Absolute direction + 1% filter with boosting remained the least-bad servable configuration. I stored the full comparison table with links to confusion-matrix plots. Emotionally, this day killed algorithm romance. Scientifically, it justified choosing XGBoost without superstition.

After the bake-off, I created a one-page “Algorithm Graveyard” poster in markdown listing each model, best honest score, main failure mode, and whether it was deployable. Logistic Regression: too weak. k-NN: unstable. SVM: slow. Trees: overfit risk. Boosting: best compromise. This poster is what I would hand a supervisor who asks, “Did you only try XGBoost?” The answer is no, and the evidence lives here.

### Full day timeline (Day 24)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.

On bake-off day the afternoon block was a tournament: each algorithm got the same walk-forward protocol, same features, and a saved confusion-matrix PNG.


**Where I learned today:** scikit-learn model comparison docs, Kaggle multi-model notebooks, confusion-matrix best practices

**What I practiced / built:** I ran a full bake-off: Logistic Regression, Decision Tree, Random Forest, SVM, k-NN, Naive Bayes, HistGradientBoosting, XGBoost.
For each I logged accuracy, ROC AUC, runtime, and confusion-matrix plots under walk-forward pressure. None unlocked a miracle. Boosting stayed least-bad; algorithm romance died productively.

**Evening reflection:** This day is the evidence behind ‘I tried many ML algorithms and gains stayed marginal.’

---

## Day 25

On the twenty-fifth day of my internship, I ran offline FinBERT scoring with Hugging Face course methods and a financial NLP Kaggle notebook. I checkpointed batches and measured headlines/minute throughput. After merge/retrain, walk-forward barely moved. A VADER-versus-FinBERT scatter showed many disagreements and little predictive lift. Better NLP did not automatically improve 48-hour direction. Production would stay slim without Torch.

I sampled headlines where FinBERT and VADER disagreed strongly and read them manually. Sometimes FinBERT seemed smarter; sometimes labels still would not have predicted two-day returns. That qualitative review prevented me from overclaiming NLP value. Hugging Face tooling was excellent; the target remained brutal.

### Full day timeline (Day 25)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Hugging Face course, financial NLP Kaggle notebooks

**What I practiced / built:** I batch-scored FinBERT, measured throughput, re-trained, and scatter-plotted VADER vs FinBERT daily averages.

**Evening reflection:** Better text encoders did not beat the 48h noise ceiling here.

---

## Day 26

On the twenty-sixth day of my internship, I implemented selective prediction after calibration/threshold readings (Google ML Crash Course + abstention articles). I plotted accuracy-on-calls versus coverage and practiced explaining the curve without jargon. Selective accuracy entered the low-to-mid 60s only at low coverage; no honest point gave 70% on most days. I compared confusion-matrix style views for “all days” versus “called days only,” saved a flat band into metadata, and accepted abstention as product honesty.

I wrote an explanation of coverage versus accuracy as a coffee-shop analogy (speaking only when sure). Then I translated it back to math. If I could only explain it mathematically, I did not understand it well enough for a product meeting.

### Full day timeline (Day 26)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Google ML Crash Course thresholds, calibration/abstention articles

**What I practiced / built:** I swept Flat bands, plotted coverage vs selective accuracy, and compared all-day vs called-day confusion views.

**Evening reflection:** Abstention became the honesty feature, not a UI decoration.

---

## Day 27

On the twenty-seventh day of my internship, I packaged ML artifacts: pickles, `model_meta.json`, evaluation reports, feature contracts, README retrain commands. I freeze-dried the winning config and verified a clean-shell retrain. I created a one-page “algorithms tried” appendix for supervisors. Phase 3 closed with a limited but documented, servable model.

I performed a cold-machine style rehearsal: new shell, activate venv, retrain command from README, evaluate, confirm meta file updates. Any step that existed only in my memory was rewritten into README. Reproducibility is respect for future readers.

### Full day timeline (Day 27)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Model packaging practices from scikit-learn/joblib docs + README-driven reproducibility

**What I practiced / built:** I finalized pickles, `model_meta.json`, experiment appendix, and clean-shell retrain verification.

**Evening reflection:** A limited documented model beats an undocumented ‘promising’ notebook.

---


# Phase 4 — Prediction API and frontend foundations (Days 28–35)

---

## Day 28

On the twenty-eighth day of my internship, I built live `PredictionService` using FastAPI bigger-application patterns and joblib docs. Feature-order mismatches, infinities, and empty news frames dominated debugging. I centralized `FEATURE_COLUMNS` and designed a UI JSON contract (direction, confidence, horizon, as_of). I wrote manual key assertions before frontend existed. When `/predict/AAPL` worked across several watchlist tickers, inference became a product path.

I compared prediction outputs across AAPL/MSFT/TSLA and logged cases where Flat appeared. I verified the flat band read from metadata rather than a hardcoded magic number. FastAPI service boundaries kept this logic testable without UI noise.

### Full day timeline (Day 28)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** FastAPI service patterns, joblib persistence docs

**What I practiced / built:** I built live PredictionService, fixed feature-order bugs, and locked a UI JSON contract with manual assertions.

**Evening reflection:** Inference is a product path only after sad-path testing.

---

## Day 29

On the twenty-ninth day of my internship, I hardened `/news` and `/predict` with fallbacks and structured errors after vendor limit docs and FastAPI HTTPException examples. I simulated rate-limit payloads and nonsense tickers. Sad paths stopped becoming 500s. Reliability is invisible when present.

I built a failure-injection script that temporarily broke news URLs and confirmed UI-facing API warnings. This was inspired by reliability stories from engineering blogs and made the backend demo-safe.

### Full day timeline (Day 29)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Vendor rate-limit docs, FastAPI HTTPException examples

**What I practiced / built:** I added news fallbacks, simulated 429/empty feeds, and stopped turning vendor pain into 500s.

**Evening reflection:** Reliability work is invisible when it succeeds.

---

## Day 30

On the thirtieth day of my internship, I began React as a true beginner again. I completed **W3Schools React** sections on components, props, and events, plus quizzes until I scored full marks. I revised ES6 on **W3Schools JavaScript** (map, arrows, destructuring). I followed the official **React docs** “Learn React” and a **freeCodeCamp** React beginner video project. I scaffolded Vite + React + TypeScript from the Vite guide. I broke JSX on purpose and read overlays. Afternoon vocabulary: SPA, bundler, lockfile, `VITE_` variables.

I retyped basic React components from W3Schools without looking until I could create props + map lists from memory. Active recall hurt and worked. freeCodeCamp’s project pacing reminded me to keep components small.

### Full day timeline (Day 30)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.

On first React day the practice block was W3Schools quizzes + rebuilding components from memory before touching SignalForge screens.


**Where I learned today:** W3Schools React + JS ES6, React official Learn React, freeCodeCamp React beginner project, Vite guide

**What I practiced / built:** I scaffolded Vite React TypeScript, completed props/events quizzes at full marks, and practiced hot-reload debugging.

**Evening reflection:** I accepted beginner status again and paid the frontend tuition.

---

## Day 31

On the thirty-first day of my internship, I designed SignalForge visuals. I revised **W3Schools CSS** flexbox/grid/variables and practiced layouts on CodePen before porting into `index.css`. I studied Refactoring UI free samples and finance-site screenshots for taste. CSS variables defined forest/mint/coral. I built top bar + hero and asked a non-finance friend what the product did in five seconds; confusion forced a copy rewrite. Brand first, clutter second.

```css
:root {
  --forest: #0b3d2e;
  --mint: #1a9e6a;
  --coral: #c45c4a;
  --paper: #ffffff;
}
```

I created a style inventory page locally that rendered buttons, labels, and color tokens. It became my CSS laboratory before touching business components. W3Schools grid exercises transferred directly into dashboard layout choices.

### Full day timeline (Day 31)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.

On CSS day I kept a CodePen lab open beside `index.css` and ported only patterns that survived a non-finance friend’s five-second test.


**Where I learned today:** W3Schools CSS flexbox/grid/variables, CodePen layout drills, Refactoring UI samples

**What I practiced / built:** I defined design tokens, built brand/topbar/hero, and user-tested five-second comprehension with a non-finance friend.

**Evening reflection:** Taste and clarity are engineering deliverables too.

---

## Day 32

On the thirty-second day of my internship, I built `TickerSelector` and `QuoteSummary` as React function components using composition lessons from React docs/W3Schools. TypeScript interfaces came from the TS Handbook. Mock seeded series let me style without API dependence. I added `aria-label`s after W3Schools accessibility intro notes. The compiler rejecting bad props felt like a tireless supervisor.

I wrote Story-like manual states for QuoteSummary (loading, loaded, error) even before full API wiring. Thinking in states early made Day 34 panels faster. TypeScript interfaces prevented “optional maybe” chaos.

### Full day timeline (Day 32)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** React component composition docs, TypeScript Handbook interfaces, W3Schools accessibility intro

**What I practiced / built:** I built TickerSelector/QuoteSummary, mock seeded series, typed props, and aria-labels.

**Evening reflection:** TypeScript became a supervisor that never gets tired.

---

## Day 33

On the thirty-third day of my internship, I implemented `PriceChart.tsx` with **Recharts** after Recharts docs and a freeCodeCamp React charts tutorial. I briefly compared Chart.js versus Recharts via blog posts and stayed with Recharts for React ergonomics. CSS percentage-height bugs sent me back to W3Schools CSS height lessons. I styled strokes/fills/tooltips to SignalForge colors, stress-tested empty/one-point arrays, and watched ticker switches animate cleanly. The UI finally felt like market software.

```tsx
export function PriceChart({ data, isPositive }: PriceChartProps) {
  const stroke = isPositive ? '#1A9E6A' : '#C45C4A'
  return (
    <ResponsiveContainer width="100%" height="100%">
      <AreaChart data={data}>...</AreaChart>
    </ResponsiveContainer>
  )
}
```

I benchmarked chart re-render smoothness while switching tickers quickly. When animation jank appeared, I simplified tooltip formatters. Recharts docs examples helped, but profiling in the browser taught the real lesson.

### Full day timeline (Day 33)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Recharts docs, freeCodeCamp React chart tutorial, Chart.js vs Recharts comparisons, W3Schools CSS height

**What I practiced / built:** I implemented PriceChart with gradients/tooltips/responsive container and stress-tested empty data arrays.

**Evening reflection:** Users trust polished charts faster than raw tables.

---

## Day 34

On the thirty-fourth day of my internship, I built `SentimentPanel` and `PredictionPanel` as separate components. Conditional rendering practice came from W3Schools React lists/conditionals. Each panel handled loading/error/success. I forced fake client errors to verify sad-path UI. CSS used grids, tokens, and status colors; repeated chrome moved into shared classes. Flat/abstain microcopy took multiple revisions. PRD panels finally existed as resilient React pieces.

I extracted presentational subpieces inside panels (badges, meters, headline rows) to avoid one giant JSX blob. React docs composition examples guided the split. CSS class reuse kept visual language consistent across prediction and sentiment.

### Full day timeline (Day 34)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** W3Schools React conditionals/lists, microcopy heuristics summaries

**What I practiced / built:** I built SentimentPanel/PredictionPanel with loading/error/success states and shared CSS panel classes.

**Evening reflection:** Sad-path UI is part of frontend completeness.

---

## Day 35

On the thirty-fifth day of my internship, I centralized networking in `stockApi.ts` after MDN Fetch and W3Schools Fetch API pages. I configured Vite proxy from Vite docs and wrote OHLCV→`StockQuote` adapters. I annotated helpers with comments mapping to backend routes. `npm run build` + TypeScript Handbook debugging closed Phase 4: UI ready to marry backend.

I wrote fake backend fixtures and pointed the client at them once to test adapters offline. MDN fetch error-handling patterns shaped try/catch messaging. Build passed only after I respected TypeScript instead of fighting it with `any`.

### Full day timeline (Day 35)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** MDN Fetch API, W3Schools Fetch, Vite proxy docs, TypeScript Handbook

**What I practiced / built:** I centralized stockApi.ts, wrote adapters, annotated route mappings, and fixed build-time type errors.

**Evening reflection:** One networking module prevents fetch chaos later.

---


# Phase 5 — Integration, history, and product honesty (Days 36–42)

---

## Day 36

On the thirty-sixth day of my internship, live quote integration hit CORS immediately. I fixed local dev with Vite proxy + FastAPI CORSMiddleware using FastAPI CORS docs and MDN’s CORS article. I captured before/after Network screenshots for my portfolio. Seeing `/api/stock/AAPL` return 200 and fill my chart was the first true product heartbeat. I documented the two-terminal run order permanently.

I documented the exact CORS error text in my learning log so future students can search it. Then I verified proxy rewrite paths with intentional wrong URLs to see failure modes. Integration literacy is mostly careful observation.

### Full day timeline (Day 36)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** FastAPI CORS docs, MDN CORS article, browser Network-tab workflows

**What I practiced / built:** I wired live quotes through `/api` proxy, captured CORS failure/success screenshots, and verified chart fill from `/stock`.

**Evening reflection:** First heartbeat of a single product instead of two homework parts.

---

## Day 37

On the thirty-seventh day of my internship, I parallelized quote/sentiment/prediction requests with `useEffect` cancellation (React docs effects + W3Schools useEffect). I used React DevTools after a YouTube DevTools tutorial to inspect state during rapid ticker switching. TypeScript interfaces caught payload drift. Separate panel errors kept one vendor outage from blanking the page. Network tab confirmed parallel calls, not waterfalls.

I added console debug flags temporarily to prove cancellation worked when switching tickers mid-flight. React DevTools made state transitions visible. Parallel requests were not just performance—they were UX respect.

### Full day timeline (Day 37)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** React useEffect docs, W3Schools useEffect, React DevTools tutorial videos

**What I practiced / built:** I parallelized three fetches with cancellation, inspected state while thrashing tickers, and split panel errors.

**Evening reflection:** Integration quality shows up in race conditions.

---

## Day 38

On the thirty-eighth day of my internship, I used the live dashboard as a skeptic. An UP badge without historical accountability felt incomplete. I drafted Prediction History requirements and wireframes, including performance placeholders from evaluation notes and algorithm bake-off evidence. Governing question: “When does SignalForge actually work?” not “Can we claim 70%?” Acceptance criteria: show weak slices, keep Flat as abstain, no vanity metrics.

I interviewed myself: “What would a skeptical quant ask?” and wrote the answers into history-page requirements. Confusion-matrix appendix and bake-off poster fed the performance slices. Product management emerged from technical evidence.

### Full day timeline (Day 38)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Product critique practice + re-reading evaluation notes/confusion-matrix appendix

**What I practiced / built:** I specified Prediction History fields/slices and chose the ‘when does it work?’ framing over 70% vanity.

**Evening reflection:** Skepticism became a feature requirement.

---

## Day 39

On the thirty-ninth day of my internship, I built `prediction_history.json`, `HistoryService`, and `GET /history`. I rejected live walk-forward recomputation for page-load speed. I verified Overall 53.1% and ticker/regime slices, protected SPA/API collisions, saved an example payload fixture, and confirmed the JSON was human-readable for supervisors inspecting artifacts directly.

I validated history JSON with both `/docs` and a Python `json.load` script. I also checked that percentages formatted cleanly for UI consumption. Contracts between backend and React remained a first-class concern.

### Full day timeline (Day 39)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** FastAPI router patterns, JSON schema-as-contract thinking

**What I practiced / built:** I built history dataset/service/route, verified 53.1% slices, and saved fixtures for supervisor inspection.

**Evening reflection:** Accountability needs an endpoint, not only a notebook.

---

## Day 40

On the fortieth day of my internship, I learned SPA routing from **React Router** docs and conceptual multipage-vs-SPA comparisons. I split `DashboardPage`/`HistoryPage` and placed the required CTA:

```tsx
<Link to="/history" className="history-cta-button">View Prediction History</Link>
```

I styled history cards/table/badges in CSS until color semantics matched dashboard panels. I finger-checked all eight required columns. Dashboard→History→Back finally felt like one product with a conscience.

I tested browser back button behavior and direct URL entry to `/history`. React Router docs on navigating and linking prevented cargo-cult routing. CSS table overflow on small screens was fixed only after real laptop resizing, not guesswork.

### Full day timeline (Day 40)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.

On history-page day verification meant finger-checking all eight table columns against the written requirement list.


**Where I learned today:** React Router docs, SPA vs MPA conceptual comparisons, CSS grid/table overflow patterns

**What I practiced / built:** I added routing, HistoryPage cards/table/badges, and the bottom CTA ‘View Prediction History’; finger-checked eight columns.

**Evening reflection:** Navigation made the product feel larger than one screen.

---

## Day 41

On the forty-first day of my internship, I executed a QA matrix spreadsheet: ticker × endpoint × expected UI behavior. I tested backend-down states, recovery, history keys, spinners, and TypeScript build. Unglamorous fixes, professional confidence.

I invited a friend to click through the QA checklist while I watched silently. Fresh users find issues owners normalize. Two wording bugs and one spinner edge case appeared immediately.

### Full day timeline (Day 41)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** QA checklist methods / exploratory testing heuristics

**What I practiced / built:** I executed a ticker×endpoint QA matrix, backend-down tests, and build verification.

**Evening reflection:** Unglamorous testing is how demos survive.

---

## Day 42

On the forty-second day of my internship, I wrote long-form documentation until I could explain ETL, algorithm bake-off, confusion-matrix reading, React component tree, CSS structure, and history philosophy without notes. I aligned report claims with actual matrix images and algorithm tables so docs could not drift from evidence.

I aligned every experimental claim in the technical report with a figure filename or table row. If evidence was missing, I deleted the claim. Documentation integrity is part of ML ethics for interns too.

### Full day timeline (Day 42)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Technical writing practice; aligning claims to artifacts

**What I practiced / built:** I rewrote docs until I could explain bake-off, matrices, React tree, and history philosophy without notes.

**Evening reflection:** If I cannot explain it, I do not own it yet.

---


# Phase 6 — Deployment, final QA, and closure (Days 43–47)

---

## Day 43

On the forty-third day of my internship, I learned Docker from the official getting-started guide, a freeCodeCamp Docker tutorial, and Render Dockerfile examples. Multi-stage builds failed on npm paths and Python deps repeatedly. I compared image sizes with/without Torch and kept production slim. Eventually UI+API shared one origin locally via `docker build` / `docker run`.

I rebuilt the Docker image twice from a clean cache to ensure Dockerfile instructions were complete. freeCodeCamp’s Docker mental models (image vs container) finally stuck when I could explain them while waiting for builds.

### Full day timeline (Day 43)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Docker getting started, freeCodeCamp Docker, Render Dockerfile examples, multi-stage best practices

**What I practiced / built:** I dockerized UI+API, failed builds, compared Torch-free image size, and ran local container smoke tests.

**Evening reflection:** Containers make ‘works on my machine’ negotiable.

---

## Day 44

On the forty-fourth day of my internship, I deployed on **Render** using blueprint documentation and secret-management guides. I watched logs live, matching lines to FastAPI startup and static mounts. SPA deep links broke until fallback exclusions were fixed. Cold starts scared me. When `https://signalforge-1m8z.onrender.com` loaded, I refreshed too many times out of disbelief.

I wrote a deploy timeline with timestamps from Render logs: build start, dependency install, migrate-less boot, first health check. Turning logs into a narrative made cloud deployment less mystical and more debuggable.

### Full day timeline (Day 44)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.

On deploy day the verification block was production URL checks after cold start, not only green build logs.


**Where I learned today:** Render blueprint docs, platform secrets guides, SPA hosting gotchas

**What I practiced / built:** I deployed, watched logs, fixed deep-link fallbacks, and verified the public URL under cold start.

**Evening reflection:** Public URL is a different kind of done.

---

## Day 45

On the forty-fifth day of my internship, I audited production with a smoke checklist: health/stock/news/predict/history, hard refresh on `/history` (SPA hosting gotchas from Stack Overflow), secret hygiene, static assets. I updated `DEPLOY.md` from Render/Railway docs for reproducibility.

I repeated production smoke tests after a cold start and after a warm start, noting latency differences. Free-tier reality became part of user expectations I documented honestly.

### Full day timeline (Day 45)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Production smoke-test checklists, Stack Overflow SPA refresh issues

**What I practiced / built:** I audited live endpoints and `/history` hard refresh, then updated DEPLOY.md from reality.

**Evening reflection:** ‘Up’ is not ‘verified’ until checked.

---

## Day 46

On the forty-sixth day of my internship, I polished deliverables and compiled a citation list of learning sources used across the 47 days (W3Schools, Coursera, Kaggle, MDN, StatQuest, Hugging Face, freeCodeCamp, Postman, Docker/Render docs). I wrote an honest “two more weeks” list: live prediction-log persistence, calibration, richer regime tagging, automated tests.

I organized certificates/course progress screenshots (Coursera/Kaggle) and tutorial links into an appendix folder for portfolio review. The internship was code plus a learning trail.

### Full day timeline (Day 46)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Source citation hygiene for internship portfolios

**What I practiced / built:** I compiled learning-source appendix and an honest next-steps list without fake completion.

**Evening reflection:** Integrity includes unfinished work named clearly.

---

## Day 47

On the forty-seventh day of my internship, I rehearsed a full viva: problem, ETL, EDA visualizations, confusion matrices, algorithm bake-off (and why gains were small), XGBoost + Flat abstain, React components/CSS, history page, Render demo. I practiced fluent answers to “Where did you learn hooks?” and “Which models did you try?” Then I clicked the real journey one last time. Day 1 me feared the word API. Day 47 me had designed, validated, integrated, and deployed one. I remain a third-year student with more depth to gain—but I now know how to learn in public, compare models without romance, and ship.

I recorded a full demo rehearsal video for myself and watched it critically: too much jargon in minute three, too little confusion-matrix explanation in minute eight, rushed React component story. I rehearsed again until the story was human. That final practice was the real end of Day 47.

### Full day timeline (Day 47)

**08:30–10:30 — Study block.** I sat with tutorials and documentation only. No feature pressure. I took handwritten notes, then retyped them into `learning-log.md` with the source name (W3Schools, Coursera, Kaggle, MDN, official docs, etc.). If I could not explain a concept without looking, I repeated the lesson.

**10:45–13:00 — Guided practice.** I reproduced tutorial examples in a scratch folder/notebook until they worked without copy-paste. I intentionally broke inputs to read error messages. I compared at least two sources when concepts conflicted.

**14:00–17:30 — Project implementation.** I applied the day’s concept directly to SignalForge files. I committed logical units locally when possible, wrote comments for future me, and updated checklists. I captured screenshots of plots, Swagger responses, or UI states when relevant.

**17:30–18:30 — Verification + reflection.** I re-ran the day’s artifact (script, endpoint, component, or plot), recorded what still failed, and wrote tomorrow’s first task in one sentence. I also noted one thing I would teach a junior classmate from the day—because teaching exposes shallow understanding.


**Where I learned today:** Presentation rehearsal / mock viva technique

**What I practiced / built:** I rehearsed algorithms-tried, confusion-matrix interpretation, React/CSS decisions, and accuracy honesty, then ran the live demo path end-to-end.

**Evening reflection:** Day 1 feared API. Day 47 shipped one. I am still learning—and now I know how.

---


# Appendix A — Learning sources by topic

| Topic | Where I learned it |
|---|---|
| HTML/CSS/JS/HTTP/JSON | W3Schools, MDN Web Docs |
| React components, hooks, conditional rendering | W3Schools React, React official docs, freeCodeCamp |
| TypeScript | TypeScript Handbook |
| Fetch / AJAX concepts | W3Schools, MDN, Postman Learning Center |
| FastAPI / Uvicorn | Official FastAPI tutorial, TestDriven.io |
| Pandas / EDA / cleaning | Kaggle Pandas, Data Cleaning, Data Visualization |
| Charts / statistical plots | Matplotlib, Seaborn, StatQuest, Kaggle viz courses |
| ML intuition & metrics | Coursera (Andrew Ng), Google ML Crash Course, StatQuest, scikit-learn docs |
| Model practice / bake-offs | Kaggle Intro to ML + XGBoost notebooks, scikit-learn |
| Sentiment / NLP | Coursera NLP modules, Hugging Face course, Kaggle sentiment notebooks |
| Indicators / market concepts | Investopedia, Kaggle technical-analysis notebooks |
| Git | W3Schools Git, GitHub Docs |
| Docker / Render | Docker getting started, freeCodeCamp Docker, Render docs |

# Appendix B — Algorithms explored

Logistic Regression, Decision Tree, Random Forest, Linear SVM, k-NN, Naive Bayes, Histogram Gradient Boosting, and XGBoost were all tried under honest validation pressure with accuracy/AUC and confusion matrices. None delivered a transformative leap on this noisy 48-hour task. XGBoost remained the least-bad servable choice; Flat/abstain became the honesty layer.

# Appendix C — Code map

| Concern | Location |
|---|---|
| Stock API | `backend/services/stock_service.py`, `routers/stock.py` |
| News/sentiment | `services/*news*`, `sentiment_service.py`, `routers/news.py` |
| Features/market | `stock_feature_service.py`, `market_context_service.py` |
| Train/eval | `backend/ml/train_model.py`, `model_meta.json` |
| Inference | `prediction_service.py`, `routers/predict.py` |
| History | `routers/history.py`, `prediction_history.json`, `HistoryPage.tsx` |
| Dashboard UI | `DashboardPage.tsx`, `src/components/*`, `index.css` |
| Deploy | `Dockerfile`, `render.yaml`, `DEPLOY.md` |
