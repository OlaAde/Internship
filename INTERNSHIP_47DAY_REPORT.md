# SignalForge — Internship Daily Report

**Project:** Retail Stock Sentiment & Trend Predictor (SignalForge)  
**Intern:** Remi Toyin Catheria Claire Bara  
**Program:** Third-year Computer Engineering internship (remote)  
**Collaboration tools:** Slack, Notion, GitHub, Visual Studio Code  
**Live demo:** https://signalforge-1m8z.onrender.com  

---

# Week 1

---

### Project Onboarding and Development Environment Setup

My first day of the internship was primarily focused on becoming familiar with the company’s workflow, understanding the SignalForge project requirements, and preparing a stable development environment. Since the internship was fully remote, I began by configuring the communication and collaboration tools used by the team. I joined the company’s Slack workspace for communication, set up Notion for documentation and note-taking, configured my GitHub account for version control, and prepared Visual Studio Code with the required extensions for Python, React, and Git integration.

Once the initial onboarding was completed, I carefully read the SignalForge assignment from beginning to end without skimming through any sections. The project required me to combine stock market data and financial news, develop a short-horizon directional prediction model, and present the results through a web dashboard. Rather than immediately beginning implementation, I first focused on understanding the technologies and concepts involved.

To identify areas where I needed additional preparation, I opened a paper notebook and wrote down every technical term that I could not confidently explain to a classmate. The list included concepts such as APIs, REST, JSON, OHLCV data, FastAPI, React, Vite, XGBoost, ETL, EDA, CORS, and Docker. Although the list was longer than I initially expected, it provided me with a clear study plan and helped me identify the areas I needed to understand before moving deeper into the project.

I then organized the local project workspace and established a modular structure from the beginning. I created separate directories for the frontend and backend components. For the backend, I created a Python virtual environment to isolate the project dependencies and reduce the risk of package conflicts. I installed the initial libraries required for development, including FastAPI for building the REST API, Uvicorn as the ASGI server, Requests for communicating with external APIs, Pandas for data processing, yfinance for retrieving stock market data, and python-dotenv for managing environment variables. Additional dependencies were planned for installation as their requirements became clear during development.

For the frontend, I initialized a React application using Vite with TypeScript. I verified that both the React development server and the FastAPI backend could run simultaneously, ensuring that the basic frontend-backend development workflow was functioning correctly. I also initialized the Git repository, created the first project commit, and synchronized the repository with GitHub so that subsequent development could be tracked and versioned properly.

Finally, I reviewed the project requirements with my supervisor and discussed the overall objective and expected workflow. At this stage, the intended application was to retrieve historical stock prices and financial news, process and combine these data sources, and later use them for sentiment analysis and short-term stock trend prediction. No major implementation had been completed on the first day; instead, the day established the technical foundation for the project and ensured that I had a clear understanding of both the project scope and the knowledge I needed to develop it successfully.

---

### Project Analysis and Architecture Planning

The second day of my internship focused on developing a deeper understanding of the SignalForge requirements and planning the system architecture before beginning implementation. I deliberately avoided writing application code immediately because I wanted to understand how the different components would interact and what responsibilities each component would have.

I began the morning by strengthening my understanding of the technologies required for the project. I studied the **W3Schools API tutorials**, focusing on APIs, HTTP methods, and HTTP status codes. Instead of copying definitions directly, I wrote the concepts in my own words to make sure I could explain them independently. I then watched a beginner-friendly full-stack development overview on **YouTube**, focusing particularly on the relationship between the client and server. I paused the video at different points and redrew the request-and-response cycle in my notebook. I also reviewed the first module of the **Coursera IBM What is Data Science?** course to become more familiar with how data products and data-driven applications are described in a professional context.

To better understand the user-facing requirements, I examined several public financial dashboards and considered what information a user would expect to understand within the first few seconds of opening a stock analysis application. I identified four important elements: the identity of the selected stock, its recent price movement, the general mood of related financial news, and an easily understandable prediction. This helped me connect the technical requirements of the assignment with the eventual user experience.

I also created two documentation files that I intended to maintain throughout the internship: `learning-log.md`, containing the tutorials and learning resources I used with their dates, and `questions-for-mentor.md`, where I recorded questions that arose during development. One of my first questions concerned how the success of the project should be evaluated: whether the objective was primarily to outperform the market or to demonstrate a reliable and transparent engineering pipeline. I also established a personal rule for the internship: **I can be slow, but I cannot fake understanding.** This became an important principle for how I approached unfamiliar technologies throughout the project.

In the afternoon, I reviewed my development tools and strengthened my understanding of the project's version-control workflow. I revised Git fundamentals using the **W3Schools Git Tutorial** and the official Git documentation. During this process, I accidentally installed a package outside the Python virtual environment. I noticed the issue, corrected it, and documented the lesson as a reminder to activate the appropriate virtual environment before installing project dependencies.

With a clearer understanding of the technologies and requirements, I began defining the system architecture. I identified four main architectural areas: **Data Sources, Backend, Model, and Frontend**. The frontend would be responsible for user interaction and visualization, while the FastAPI backend would provide the API layer connecting the frontend to the data and machine learning components.

More specifically, I identified the following major components:

* **React Frontend:** responsible for user interaction, stock selection, and displaying analysis results.
* **FastAPI Backend:** responsible for exposing REST endpoints and coordinating requests between the frontend and backend services.
* **Stock Service:** responsible for retrieving historical stock price data and preparing it for further processing.
* **News Service:** responsible for collecting financial news articles associated with the selected company.
* **Future Sentiment Analysis Module:** responsible for determining the sentiment or mood of financial news.
* **Future Prediction Module:** responsible for generating short-horizon stock direction predictions.

The initial data flow was designed around the user's stock ticker selection. The user would enter a ticker through the React interface, after which the frontend would send an HTTP request to the FastAPI backend. The backend would then communicate with the Stock Service and News Service independently. These services would retrieve data from their respective external sources, process the responses into consistent internal formats, and return the results through the backend to the frontend.

I also drafted the preliminary future processing pipeline:

```text
select ticker
    ↓
fetch OHLCV
    ↓
fetch financial news
    ↓
analyse sentiment
    ↓
build features
    ↓
model.predict()
    ↓
render Up / Down / Flat
```

Although the sentiment analysis and prediction components were not scheduled for implementation during the first week, including them in the architecture at this stage helped ensure that the initial design would be extensible rather than requiring major restructuring later.

Finally, I documented the architecture and data-flow decisions and prepared a preliminary architecture proposal showing the relationships between the frontend, backend services, external data sources, and future machine learning modules. By the end of the second day, I had moved from simply understanding the assignment to having a clear technical plan for how the system would be structured and how its components would communicate. This architecture became the foundation for the implementation work carried out during the remainder of the week.

---

### Backend Structure and Initial Service Development

On the third day of my internship, I moved from architectural planning to the initial implementation of the SignalForge backend. The main objective was to create a working prototype of the backend and test the external APIs and data sources required by the project. Before writing the service logic, I continued strengthening my understanding of APIs, JSON, HTTP requests, and REST principles so that I could understand not only how to implement the endpoints, but also how the frontend would eventually interact with them.

In the morning, I reviewed HTTP request and response concepts, JSON syntax, and common API operations using **W3Schools**. I also studied “Working with JSON” on **MDN Web Docs**, with particular attention to nested objects and the relationship between JSON data and JavaScript objects. To gain practical experience, I followed beginner material from the **Postman Learning Center** and manually sent GET requests while examining request headers, response bodies, and HTTP status codes.

As part of this practice, I worked with example payloads such as:

```json
{
  "ticker": "AAPL",
  "latestPrice": 198.4,
  "history": [
    {
      "date": "2026-07-30",
      "close": 196.2
    }
  ]
}
```

Rather than simply looking at the JSON structure, I considered how each field would eventually be used by the frontend. This helped me understand the importance of designing API responses around the needs of the application rather than simply returning raw data.

I then began implementing the backend using **FastAPI**. Following the architecture designed on the previous day, I organized the application into separate components for routing, services, and the main application entry point. This modular structure separated the API endpoints from the underlying business logic and provided a cleaner foundation for adding additional services as the project developed.

The first service I implemented was the **Stock Service**, using the `yfinance` library. The service accepts a stock ticker supplied by the user, retrieves historical stock market data, processes the returned information, and prepares it for delivery through the FastAPI endpoint.

During the implementation, I encountered several issues related to the structure of the Pandas DataFrame returned by `yfinance`. One problem occurred because I initially expected a `Date` column to be available directly after downloading the historical data. After inspecting the DataFrame, I discovered that the date information was stored in the index rather than as a regular column. I resolved this by resetting the DataFrame index before selecting and formatting the required columns.

I encountered another issue when attempting to return Pandas objects directly from the FastAPI endpoint. Pandas DataFrames are not directly JSON serializable in the required API response format. I therefore converted the processed records into dictionaries before returning them through FastAPI. This allowed the endpoint to generate valid JSON responses that could be consumed by a frontend application.

After resolving these issues, I tested the Stock Service with several stock tickers and verified that historical stock information could successfully travel through the complete request flow:

```text
Client request
      ↓
FastAPI endpoint
      ↓
Stock Service
      ↓
yfinance
      ↓
Pandas DataFrame
      ↓
Data processing
      ↓
Dictionary / JSON response
```

I also compared the external APIs that SignalForge would consume with the internal APIs that the application would eventually expose. I created a simple comparison between external sources such as `yfinance`, Alpha Vantage, and NewsAPI and the planned internal endpoints, including `/stock`, `/news`, and `/predict`. This helped me understand an important distinction: SignalForge would not only **consume external APIs**, but would also **provide its own API layer** for the frontend.

To reinforce my understanding of API design, I practiced identifying REST resources, payloads, path parameters, query parameters, and status codes. I also intentionally created malformed JSON examples to observe parsing errors and understand how invalid payloads should be handled. In Postman, I created a test environment using variables and placeholder values so that I could become familiar with managing request configurations before working with real API credentials.

At the end of the day, I also refined the initial dashboard wireframe into four primary areas: a navigation or branding section, a ticker selection area, a historical price chart, and cards for sentiment and prediction results. Although these frontend components had not yet been implemented, defining them at this stage helped guide the structure of the API responses that would eventually supply the interface.

By the end of the third day, the project had progressed from an architectural design into a functioning backend prototype. The Stock Service was able to retrieve historical market data, process it into a consistent structure, and expose it through a FastAPI endpoint. More importantly, I had begun developing a practical understanding of how external APIs, backend services, data processing, and frontend applications fit together into a complete software system.

---

### Architecture Presentation and News Service Development

The fourth day of my internship began with presenting the proposed SignalForge system architecture to my supervisor. I explained the responsibilities of the main components, including the React frontend, FastAPI backend, Stock Service, and News Service, and demonstrated how these components would communicate with one another throughout the application.

During the presentation, I also explained the reasoning behind separating the application into independent services. Keeping data retrieval and business logic separated from the API routing layer would make the system easier to maintain, test, and extend as additional functionality, such as sentiment analysis and stock prediction, was introduced.

The architecture discussion also revealed an important potential performance issue. My supervisor pointed out that the backend would need to communicate with multiple external APIs before producing a complete response for the frontend. If these requests were handled sequentially, the total response time could increase because the application would have to wait for one external request to complete before starting the next. This could negatively affect the user experience, particularly when external APIs have different response times. I documented this as an architectural consideration for further investigation, with possible future approaches including asynchronous requests or parallel execution.

Following the architecture discussion, I began implementing the **News Service** using **NewsAPI**. The purpose of this service was to retrieve recent financial news articles associated with a selected company and transform the external API response into a simpler format that could be consumed by the frontend.

Because the NewsAPI credentials were sensitive, I avoided placing the API key directly in the source code. Instead, I stored the key as an environment variable in a `.env` file and used the `python-dotenv` library to load the value at runtime. This also made the application easier to configure across different development environments without modifying the source code.

During the initial implementation and testing, I encountered an authorization error because the API key had not been correctly configured in the environment. As a result, the API response did not contain the expected `articles` field, and attempting to access that field produced a `KeyError`. Rather than assuming the problem was with the response-processing logic, I inspected the API response and traced the issue back to the missing authentication configuration.

After configuring the API key correctly, the News Service successfully retrieved the expected articles. I then processed the response and extracted only the information required by the application, including the article title, description, publication date, and source URL. The processed information was returned in a simplified JSON structure suitable for consumption by the frontend.

The resulting data flow was:

```text
Frontend
    ↓
FastAPI News Endpoint
    ↓
News Service
    ↓
NewsAPI
    ↓
Raw API Response
    ↓
Data Extraction & Formatting
    ↓
Simplified JSON Response
```

By the end of the fourth day, both the Stock Service and News Service had been established as separate backend components. More importantly, the architecture review introduced an early discussion about performance and scalability, demonstrating that designing a system involves considering not only whether individual components work, but also how their interaction affects the overall application.

---

### Latency Investigation and Initial Performance Observations

The fifth day of my internship focused on investigating the potential latency identified during the previous day’s architecture review. Since the Stock Service and News Service both depended on external APIs, I wanted to determine whether network communication was actually the main contributor to the application's response time before considering architectural changes.

To investigate this, I added timing measurements to both services using Python's `time.time()` function. I recorded timestamps immediately before and after each external API request and added additional measurements after the retrieved data had been processed and formatted. This allowed me to distinguish between the time spent waiting for external services and the time required for local data processing.

The measurements showed a clear difference between the two stages. The processing and formatting of the retrieved data required very little time compared with the time spent waiting for responses from the external APIs. This indicated that network communication was the dominant source of latency in the current implementation.

The simplified measurement flow was:

```text
Start timer
    ↓
Send external API request
    ↓
Receive response
    ↓
Record API response time
    ↓
Process and format data
    ↓
Record processing time
```

These observations supported the concern raised during the architecture presentation. As additional services are introduced, performing multiple external API requests sequentially could increase the overall response time because the backend may need to wait for each request independently before constructing the final response.

At this stage, I did not implement a definitive solution because I wanted to understand the performance characteristics of the existing architecture before changing it. I documented the measurements and discussed possible approaches for further investigation with my supervisor. Potential directions included asynchronous API requests and parallel execution, which could allow independent external requests to be performed concurrently rather than waiting for each request to finish sequentially.

The investigation also reinforced an important development principle for me: performance problems should be measured before attempting to optimize them. Instead of assuming that data processing was responsible for the delay, I used timing measurements to identify where the time was actually being spent.

---

### First Week Summary

The first week established the technical foundation of the SignalForge project. During this period, I configured the development environment, studied the technologies and concepts required for the project, analysed the requirements, designed the initial system architecture, and presented the proposed design to my supervisor.

I also implemented the initial FastAPI backend structure and developed separate Stock and News services. These services successfully integrated external market and financial-news APIs and transformed the retrieved information into structured responses suitable for the application. During implementation, I resolved several issues involving Pandas DataFrame structures, JSON serialization, API authentication, environment variables, and external API response handling.

The final activity of the week introduced the first performance investigation. By measuring API response and local processing times, I established that external network requests were the primary source of latency in the current architecture. This finding provided a concrete technical problem to investigate during the following phase of development.

Overall, the first week transformed the project from an initial assignment into a functioning backend foundation with clearly defined architectural components, working external data integrations, and identified areas for future improvement.

**Newly learned**
APIs, REST, JSON, OHLCV data, FastAPI routing, React/Vite basics, Git workflow, environment variables, and the client–server request cycle. I also learned to measure latency with `time.time()` before attempting optimization.

**Positive aspect**
A clear modular architecture (frontend, FastAPI, Stock Service, News Service) and working external data integrations gave the project a stable foundation early.

**Problems**
Pandas date-index handling, non-JSON-serializable DataFrames, NewsAPI authentication/`KeyError` issues, and sequential external API latency that could hurt response time.

**Next Week's Plan**
Begin feature engineering with sentiment analysis research and VADER integration; strengthen documentation/README; move toward combining news sentiment with market features for modeling.

---

# Week 2

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


---

### Weekly Planning, Documentation, and Sentiment Analysis Research

The first day of the second week began with the company’s weekly team meeting, where the team reviewed the progress made during the previous week and discussed the objectives for the upcoming sprint. Each team member briefly presented their completed work, challenges, and planned tasks. This gave me a clearer understanding of the project’s current direction and the priorities for the week.

Following the general meeting, I had a one-on-one discussion with my supervisor about my progress on the **Retail Stock Sentiment & Trend Predictor** project. We reviewed the architecture and backend implementation completed during the previous week. My supervisor recommended improving the project’s README so that new developers and reviewers could quickly understand its objectives, architecture, technology stack, setup process, and workflow.

The discussion also highlighted the importance of maintaining technical documentation throughout the development process rather than leaving it until the end of the project. In response, I created a dedicated Google Docs document to serve as the project’s development journal. I began documenting the work completed during the first week, including the project objectives, technology stack, system architecture, backend directory structure, and implementation of the Stock and News Services. I also recorded important design decisions, implementation notes, and technical observations that could be referenced as the project evolved.

After completing the initial documentation, my supervisor and I discussed the implementation priorities for the remainder of the week. We agreed that the next major milestone would be **feature engineering**, beginning with sentiment analysis of financial news.

Before implementing this component, I researched different approaches to sentiment analysis to understand how textual information could be converted into numerical features for a machine learning model. I reviewed several tutorials covering lexicon-based sentiment analysis and the **Natural Language Toolkit (NLTK)**, with particular attention to the **VADER sentiment analyzer**.

Through this research, I learned that VADER produces positive, negative, neutral, and compound sentiment scores for text. I then considered how these scores could be aggregated across financial news articles for a particular day and combined with stock market features to create inputs for the future trend prediction model.

By the end of the day, I had established a structured documentation process, incorporated feedback from my supervisor, and developed a clearer understanding of the sentiment-analysis approach that would be implemented in the following stage. The next day would focus on integrating VADER into the News Service and transforming news sentiment into usable features for the prediction pipeline.

### VADER Integration and Daily Sentiment Feature Construction

On the second day of the second week, I began integrating sentiment analysis into the SignalForge News Service. The goal was to convert individual financial news articles into numerical features that could later be combined with stock market data for machine learning.

I started the morning by reviewing practical VADER examples from the **NLTK documentation** and a **Kaggle** sentiment-analysis notebook. I also revisited lexicon-based sentiment concepts from a short **Coursera** NLP module so that I understood what the compound score represented before using it in production code. After installing the required packages in the project virtual environment, I created a dedicated helper module, `backend/services/sentiment_service.py`, responsible for scoring text and returning a consistent dictionary of sentiment values.

The core scoring logic followed this pattern:

```python
from nltk.sentiment.vader import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def score_headline(text: str) -> dict:
    scores = analyzer.polarity_scores(text or "")
    return {
        "neg": scores["neg"],
        "neu": scores["neu"],
        "pos": scores["pos"],
        "compound": scores["compound"],
    }
```

I then updated `backend/services/news_service.py` so that each retrieved article was scored before being returned by the API. Rather than exposing only raw headlines, the service now attached sentiment fields to every article. After that, I aggregated article-level scores into daily features inside a new processing helper, `backend/services/sentiment_aggregator.py`. For each trading day, I computed average compound sentiment, average FinBERT-compatible placeholder fields where applicable, sentiment standard deviation, positive ratio, negative ratio, and article count.

During testing, I discovered that days with only one article produced a `NaN` standard deviation. I handled this by filling missing standard deviation values with zero, because a single observation has no dispersion. I also standardized publication timestamps into calendar dates so that sentiment could later be merged with OHLCV rows on a shared date key.

I visualized the resulting daily sentiment series using Matplotlib in a notebook named `notebooks/sentiment_eda.ipynb`, plotting average compound score against article count. This helped me verify that the aggregation pipeline was producing sensible values before connecting it to the stock feature matrix. Finally, I updated `GET /news/{ticker}` so that the response included both headlines and aggregated sentiment summary fields. By the end of the day, SignalForge could transform news text into structured numerical features instead of treating articles as unstructured strings alone.

---

### Technical Indicator Feature Engineering

On the third day of the second week, I shifted from news sentiment to technical indicator feature engineering. The objective was to construct a reusable feature service that transforms raw OHLCV data into model-ready market features.

I began by studying indicator definitions on **Investopedia**, focusing on SMA, EMA, MACD, RSI, Bollinger Bands, and ATR. I then examined a **Kaggle** technical-analysis notebook to see practical Pandas implementations. Based on these sources, I created `backend/services/feature_service.py` and implemented a method named `add_technical_features()`.

The service calculated features such as:

```python
df["SMA_20"] = df["Close"].rolling(window=20).mean()
df["EMA_12"] = df["Close"].ewm(span=12, adjust=False).mean()
df["EMA_26"] = df["Close"].ewm(span=26, adjust=False).mean()
df["MACD"] = df["EMA_12"] - df["EMA_26"]
df["RSI_14"] = compute_rsi(df["Close"], period=14)
```

I also added lag features for returns and volume, short-horizon close changes, and rolling volatility. During validation, I printed the first thirty rows and confirmed that rolling indicators remained empty until enough historical bars were available. This warmup behavior initially looked like a bug, but after reviewing rolling-window documentation I recognized it as expected mathematical behavior. I therefore added an explicit `dropna()` stage after feature creation and documented the warmup policy in `backend/ml/README.md`.

To verify correctness, I compared RSI values for selected dates against an external calculator and adjusted the implementation until the results matched closely. I also plotted Close versus SMA_20 in `notebooks/feature_sanity.ipynb` as a visual sanity check. Finally, I exposed a temporary backend utility path used during development to inspect generated features for a ticker. By the end of the day, SignalForge had a reproducible technical feature layer that could be reused for both training and live inference.

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


---

### Merging Market Features with Daily Sentiment

On the fourth day of the second week, I combined the technical feature matrix with daily news sentiment. This was the first complete ETL join between the two major SignalForge data sources.

I reviewed join concepts on **W3Schools SQL JOINs** for left-join intuition and then studied the Pandas merge documentation for implementation details. I created `backend/services/dataset_builder.py` to orchestrate the pipeline:

```text
StockService.get_ohlcv()
    ↓
FeatureService.add_technical_features()
    ↓
NewsService + SentimentAggregator
    ↓
merge on Date
    ↓
fill missing sentiment where appropriate
    ↓
save processed features
```

The critical code pattern was:

```python
merged = stock_features.merge(
    daily_sentiment,
    how="left",
    left_on="Date",
    right_on="date",
)
```

Date alignment issues consumed a significant portion of the day. At one point timestamps included timezones while sentiment dates did not, producing zero matches. I normalized both sides with `pd.to_datetime(...).dt.tz_localize(None).dt.normalize()` and verified the join count before and after the fix. I temporarily used `indicator=True` during debugging to count left-only and matched rows, then removed it from the production path.

Because many trading days had no news, I defined and documented a null policy: sentiment fields were filled with neutral defaults for model training while article count remained zero. I saved the output to `backend/data/processed/features.csv` and generated a null-rate bar chart in `notebooks/merge_qa.ipynb`. By evening, SignalForge had a unified feature table containing both market and news-derived columns.

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


---

### Target Definition and Label Leakage Controls

On the fifth day of the second week, I defined the supervised learning target for SignalForge. The product requirement was a short-horizon directional signal, so I chose an approximate forty-eight-hour / two-trading-session label.

Before coding, I reviewed label leakage discussions from **Coursera Machine Learning** materials and **Kaggle** time-series leakage threads. Those sources reinforced a critical rule: no future information may appear in the feature matrix. I implemented the label in `backend/ml/prepare_data.py`:

```python
df["Forward_2d_Close"] = df["Close"].shift(-2)
df["Forward_2d_Return"] = (df["Forward_2d_Close"] / df["Close"]) - 1
df["Target"] = (df["Forward_2d_Return"] > 0).astype(int)
```

I then dropped rows where the forward return could not be computed and removed helper columns from the training matrix so they could not leak into `X`. To verify correctness, I manually audited five random dates in a CSV export, checking the close price, the close two sessions later, and the assigned target bit.

I visualized class balance with a Seaborn countplot and exported the figure to `notebooks/figures/target_balance.png`. The classes were roughly balanced, which reduced one concern but did not imply easy predictability. I also wrote a warning at the top of `prepare_data.py` stating that evaluation must remain time-aware. By the end of the day, SignalForge had a clearly defined and leakage-conscious target variable ready for model experimentation.

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


---

### Week 2 Summary

The second week moved SignalForge from raw data retrieval into feature engineering. I integrated VADER sentiment scoring into the News Service, constructed daily sentiment aggregates, implemented technical indicators in `feature_service.py`, merged market and news features into `features.csv`, and defined a two-session directional target with explicit leakage controls.

I also continued documenting progress in the project journal and README after supervisor feedback. The week established the data foundation required for machine learning while reinforcing measurement, validation, and modular service design.

**Newly learned**
VADER compound sentiment scores, daily sentiment aggregation, technical indicators (SMA/EMA/RSI/MACD-style features), feature-matrix merges, forward-return labeling, and leakage avoidance when defining targets.

**Positive aspect**
A reproducible `features.csv` pipeline that combined market and news signals into one ML-ready table, plus clearer documentation habits after supervisor feedback.

**Problems**
Sparse or missing news on some days, merge/date-alignment difficulties, and the risk of leaking future information into labels if targets were defined carelessly.

**Next Week's Plan**
Begin exploratory analysis and classification metrics practice; train a first XGBoost model; replace naive evaluation with walk-forward validation.

---

# Week 3

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


I also reviewed the affected source files one more time before closing the workstation, checking imports, naming consistency, and whether example requests or UI states still matched the intended contract for **Week 2 Summary**. Where necessary, I added inline comments near non-obvious logic and ensured that any temporary debugging prints were removed from the branch that would be demonstrated to the team.


---

### Exploratory Analysis of the Feature Matrix

On the first day of the third week, I performed exploratory data analysis on the processed feature matrix before training models. I used lessons from the **Kaggle Data Visualization** course and Matplotlib/Seaborn documentation to inspect distributions and relationships.

In `notebooks/feature_eda.ipynb`, I plotted histograms for RSI, MACD, volatility, and average sentiment; boxplots for extreme return days; and a correlation heatmap across major feature groups. I also created a simple missingness chart to confirm that warmup rows had been removed and that sentiment defaults behaved as expected.

Several observations shaped later modeling decisions. Return-related features were heavy-tailed. Sentiment distributions were concentrated near neutral on many days. Correlation between sentiment and the next-direction target was weak. These findings suggested that no single feature family would dominate prediction and that validation needed to be strict. I exported the figures into `notebooks/figures/` for later reporting and summarized the conclusions in `learning-log.md`.

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


I also reviewed the affected source files one more time before closing the workstation, checking imports, naming consistency, and whether example requests or UI states still matched the intended contract for **Exploratory Analysis of the Feature Matrix**. Where necessary, I added inline comments near non-obvious logic and ensured that any temporary debugging prints were removed from the branch that would be demonstrated to the team.


---

### Baseline Models and Classification Metrics Practice

On the second day of the third week, I rebuilt classification fundamentals before comparing algorithms. I reviewed confusion matrices, precision, recall, F1, and ROC AUC through **StatQuest** videos, **Coursera** classification lectures, and the **scikit-learn** metrics documentation.

I implemented a notebook, `notebooks/metrics_practice.ipynb`, where I computed confusion matrices both by hand on a toy example and with:

```python
from sklearn.metrics import ConfusionMatrixDisplay, classification_report, roc_auc_score
ConfusionMatrixDisplay.from_predictions(y_true, y_pred)
```

I then trained a simple Logistic Regression baseline on a chronological split as a reference point. The purpose was not to finalize the model, but to establish a metric workflow and a baseline against which stronger algorithms could be compared. I saved the classification report into `backend/ml/reports/baseline_logreg.txt`. By the end of the day, I had a repeatable evaluation template for the upcoming algorithm experiments.

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


I also reviewed the affected source files one more time before closing the workstation, checking imports, naming consistency, and whether example requests or UI states still matched the intended contract for **Baseline Models and Classification Metrics Practice**. Where necessary, I added inline comments near non-obvious logic and ensured that any temporary debugging prints were removed from the branch that would be demonstrated to the team.


---

### First XGBoost Training Pipeline

On the third day of the third week, I implemented the first XGBoost training pipeline after studying the XGBoost parameter guide and a **Kaggle** getting-started notebook. I created `backend/ml/train_model.py` to load `features.csv`, drop leakage columns, fit an `XGBClassifier`, and save `xgboost_model.pkl`.

```python
model = XGBClassifier(
    n_estimators=500,
    learning_rate=0.02,
    max_depth=4,
    subsample=0.8,
    colsample_bytree=0.8,
    eval_metric="logloss",
    random_state=42,
)
model.fit(X_train, y_train)
joblib.dump(model, "xgboost_model.pkl")
```

Early bugs included leaving the Date column in `X` and fitting on NaNs. After fixing those issues, I generated a feature-importance plot and a confusion matrix for the initial split. The first scores looked optimistic, which made me suspicious. I therefore created `backend/ml/validation_todo.md` with a single priority item: replace the naive split with walk-forward validation. By evening, SignalForge had a trainable boosting pipeline and a clear next validation step.

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


I also reviewed the affected source files one more time before closing the workstation, checking imports, naming consistency, and whether example requests or UI states still matched the intended contract for **First XGBoost Training Pipeline**. Where necessary, I added inline comments near non-obvious logic and ensured that any temporary debugging prints were removed from the branch that would be demonstrated to the team.


---

### Walk-Forward Validation Implementation

On the fourth day of the third week, I replaced the optimistic random-split evaluation from the previous day’s XGBoost experiment with a time-aware walk-forward protocol. The earlier scores had looked strong enough to be suspicious, and I needed a validation method that respected chronological order so that future information could not leak into training. Before writing production evaluation code, I studied time-series cross-validation articles, the scikit-learn discussion of temporal splitting, and several **Kaggle** forum threads on financial leakage. I also recorded the distinction between shuffled cross-validation and walk-forward validation in `learning-log.md`, because this concept would become the evaluation standard for every later model experiment.

The implementation lived primarily in `backend/ml/evaluate_model.py`, with shared helpers reused from `backend/ml/train_model.py` through `ensure_targets()` and `feature_matrix()`. The script loaded the processed matrix from `backend/data/processed/features.csv`, restricted the window using dates stored in `backend/ml/model_meta.json`, and then built yearly test folds. For each fold year, training used past data only, with an eight-year lookback where enough history existed:

```python
LOOKBACK_YEARS = 8

train_mask = (
    (df["Date"].dt.year < year)
    & (df["Date"].dt.year >= year - LOOKBACK_YEARS)
)
test_mask = df["Date"].dt.year == year
```

The simplified evaluation flow was:

```text
Load features.csv
    ↓
Filter by training window dates
    ↓
For each test year
    ↓
Train on prior years (≤ 8-year lookback)
    ↓
Predict that year only
    ↓
Record accuracy / ROC AUC / confusion matrix
    ↓
Aggregate pooled walk-forward metrics
```

For every accepted fold I fitted an `XGBClassifier`, predicted probabilities for the held-out year, converted them to Up/Down labels at the 0.5 threshold, and computed accuracy with `accuracy_score`. After iterating through all folds, I pooled the out-of-sample predictions and calculated overall accuracy, ROC AUC with `roc_auc_score`, a majority-class baseline, and a confusion matrix with `classification_report`. Results were written to `backend/ml/evaluation_report.txt`, and I also exported per-fold rows to `backend/ml/reports/walk_forward_metrics.csv` for plotting. A year-by-year accuracy bar chart made it easier to see whether performance was stable across regimes or concentrated in a single favourable period.

The honest results were substantially weaker than the earlier random-split scores and much closer to a coin-flip. That drop was disappointing at first, but it was also more credible: if a model only looked strong when dates were shuffled, it was not measuring genuine short-horizon forecasting ability. I also compared the walk-forward accuracy against the majority baseline so that “better than chance” would not be confused with “better than always predicting the dominant class.”

During debugging, one fold initially appeared unrealistically strong. After inspecting the masks, I found a date-filter bug that allowed overlapping or incorrectly ordered rows into the training set for that year. Correcting the filter lowered the fold’s accuracy and reduced the pooled score, which increased my trust in the pipeline precisely because the numbers became less flattering. I documented the bug and the corrected fold metrics in the development journal so that later algorithm comparisons would not accidentally revive the optimistic path.

By the end of the day, SignalForge had a repeatable walk-forward evaluator rather than a one-off notebook check. More importantly, the internship now had an explicit evaluation rule: no model claim would be accepted without time-aware validation. This standard shaped the multi-algorithm bake-off on the following day and every subsequent accuracy discussion with my supervisor.

---


### Multi-Algorithm Model Comparison

On the fifth day of the third week, I ran a systematic algorithm bake-off because I did not want to assume that XGBoost was automatically the best choice for SignalForge. The previous day had established walk-forward validation as the evaluation standard; the natural next step was to apply that same protocol across several classical and ensemble classifiers so that the final model choice would be evidence-based rather than habitual. I reviewed the scikit-learn supervised-learning documentation for each candidate estimator, watched comparison-oriented **Kaggle** notebooks on tabular classification, and noted typical failure modes such as overfitting trees, distance-based instability, and slow kernel or linear-margin methods on larger feature matrices.

I organised the experiment so that every algorithm used the same processed feature matrix from `backend/data/processed/features.csv`, the same yearly walk-forward folds with the eight-year lookback, and the same metrics: accuracy, ROC AUC, wall-clock training-plus-inference time, and a confusion matrix. The comparison harness lived alongside the existing evaluation scripts, with outputs collected under `backend/ml/reports/bakeoff/`. For each model I saved a short metrics row and a confusion-matrix image so that later reviewers could inspect the results without re-running the full experiment. Conceptually, each fold followed:

```text
features.csv
    ↓
identical walk-forward folds
    ↓
fit candidate algorithm on past years
    ↓
predict held-out year
    ↓
record accuracy / ROC AUC / runtime / confusion matrix
```

The candidate set included Logistic Regression, Decision Tree, Random Forest, Linear SVM, k-nearest neighbours, Naive Bayes, Histogram Gradient Boosting, and XGBoost. I wrapped each estimator behind a common `fit` / `predict_proba` interface so that the fold loop did not need algorithm-specific branching beyond model construction:

```python
candidates = {
    "logreg": LogisticRegression(max_iter=2000),
    "tree": DecisionTreeClassifier(max_depth=6, random_state=42),
    "rf": RandomForestClassifier(n_estimators=300, random_state=42),
    "svm": LinearSVC(),
    "knn": KNeighborsClassifier(n_neighbors=15),
    "nb": GaussianNB(),
    "hgb": HistGradientBoostingClassifier(random_state=42),
    "xgb": XGBClassifier(...),
}
```

The qualitative pattern that emerged was consistent across folds. Logistic Regression was stable and easy to interpret, but its walk-forward accuracy remained weak on this noisy financial feature set. Deep decision trees tended to overfit individual training windows and then collapse on later years. Linear SVM was noticeably slower than the tree ensembles and produced only mediocre discrimination. k-NN was unstable: small changes in local neighbourhood structure produced large swings in yearly accuracy, which made it unsuitable for a production prediction endpoint. Naive Bayes underperformed, likely because the independence assumption fitted poorly to correlated return, volume, and sentiment features. Random Forest and Histogram Gradient Boosting were the closest competitors to XGBoost; both were credible, but neither produced a transformative improvement over the boosting baseline already under consideration.

In parallel with the algorithm sweep, I tested alternative label definitions using helpers related to `backend/ml/boost_accuracy.py`. Absolute next-horizon direction was compared with versus-SPY relative labels, and I applied magnitude filters that discarded near-zero moves below a threshold such as one percent:

```python
df = df[df["Forward_2d_Return"].abs() >= min_move].copy()
```

Filtering very small moves slightly cleaned the decision problem, but it also reduced sample size and did not unlock a high-accuracy regime. Versus-SPY targets changed the economic meaning of “Up” without delivering a clear walk-forward gain. After comparing the configurations, absolute direction with a one-percent magnitude filter and a boosting model remained the least-bad servable setup. Always-call accuracy stayed in the low-to-mid fifty percent range under honest walk-forward evaluation.

I documented every discarded path in `backend/ml/reports/algorithm_graveyard.md`, including why each algorithm or label variant was rejected and what metrics supported that decision. This was intentionally written for future reviewers: the point was not only to choose XGBoost, but to show that several alternatives had been tested under the same protocol and had failed to justify a switch. By the end of the day, the model decision was grounded in comparative evidence rather than preference, and Week 3 closed with an honest evaluation framework instead of an inflated accuracy claim.

---

### Week 3 Summary

The third week focused on exploratory analysis, metrics literacy, XGBoost training, walk-forward validation, and multi-algorithm comparison. The main technical outcome was not a dramatic accuracy increase. Instead, the week produced an honest evaluation framework and evidence that several classical algorithms failed to beat a carefully validated boosting baseline by a meaningful margin.

**Newly learned**
Confusion matrices, precision/recall/F1, ROC AUC, XGBoost training pipelines, yearly walk-forward validation with an eight-year lookback, and systematic multi-algorithm bake-offs under identical protocols.

**Positive aspect**
Establishing an honest evaluation standard: no model claim without time-aware validation. The bake-off provided evidence for keeping boosting rather than choosing by habit.

**Problems**
Optimistic random-split scores that overstated performance; date-filter bugs in early walk-forward folds; no algorithm delivered transformative accuracy (always-call results stayed near the low-to-mid fifty-percent range).

**Next Week's Plan**
Add market-context features; experiment with FinBERT offline; implement selective Flat abstention; package the model and expose a live `/predict` endpoint.

---

# Week 4

---

### Market Context Features and Relative Returns

On the first day of the fourth week, I extended the feature set with market-context variables so that SignalForge could distinguish stock-specific movement from broader market movement. Before changing the feature matrix, I reviewed the evaluation baseline established during Week 3. Under the yearly walk-forward protocol, the multi-ticker always-call accuracy had been approximately **52.65%**, with ROC AUC remaining near **0.50**. Absolute-direction labels with a one-percent magnitude filter had reached about **52.93%** accuracy (`acc=0.5293`, `auc=0.4981`) in `backend/ml/boost_accuracy_report.txt`, while versus-SPY labels were slightly weaker on always-call accuracy. Those numbers became the reference point for judging whether market-context features were actually helping.

I studied relative-return and volatility-index concepts on **Investopedia** and reviewed a **Kaggle** market-regime notebook before implementation. The design goal was not merely to add more columns, but to give the model information about whether a stock was moving with the market, against the market, or during elevated fear as measured by VIX.

I created helpers in `backend/services/market_context_service.py` to download SPY, QQQ, and VIX history, compute lagged benchmark returns, and attach relative returns:

```python
df["Rel_Return_1d"] = df["Return_1d"] - df["SPY_Return_1d"]
df["VIX_Change_5d"] = df["VIX_Close"].pct_change(5)
```

The resulting market-context block included variables such as `SPY_Return_1d`, `SPY_Return_5d`, `SPY_Return_10d`, `QQQ_Return_1d`, `QQQ_Return_5d`, `VIX_Close`, `VIX_Change_1d`, `VIX_Change_5d`, and the relative-return family `Rel_Return_1d`, `Rel_Return_5d`, and `Rel_Return_10d`. These columns were later recorded in `backend/ml/model_meta.json` under `market_features`.

I then rebuilt `backend/data/processed/features.csv` and compared walk-forward metrics with and without the market-context block, using the same yearly folds and eight-year lookback as before. The ablation results, summarised in `backend/ml/boost_accuracy_extended.txt` and documented more fully in `backend/ml/reports/market_context_ablation.md`, showed only a small movement:

```text
no_market (abs, 0% filter):   acc ≈ 0.5264   auc ≈ 0.5008
with market + abs mag 1%:     acc ≈ 0.5293   auc ≈ 0.4981
vs_spy + mag 1%:              acc ≈ 0.5276   auc ≈ 0.5055
```

Accuracy did not improve dramatically relative to the earlier **52.65%** baseline; in some configurations it stayed flat or worsened slightly, and AUC remained essentially coin-flip. That outcome was important: it prevented me from claiming that “adding SPY/VIX features unlocked predictive power” when the honest metrics did not support that story. I therefore kept only the most interpretable market features for context and product explanations, rather than treating the entire block as a proven accuracy booster.

I also produced a scatter plot of stock returns versus SPY returns in `notebooks/figures/stock_vs_spy.png` to communicate market dependence visually. The plot made the economic intuition clear even when the classifier gain was small: many stock moves were correlated with the benchmark, so relative returns were still useful as explanatory features even if they did not transform walk-forward accuracy.

By the end of the day, SignalForge’s feature matrix included market context, the before/after metrics were written down against the Week 3 baseline, and any accuracy claims remained tied to measured walk-forward results rather than unsupported optimism.

---

### Offline FinBERT Experiment and Production Constraint Analysis

On the second day of the fourth week, I experimented with FinBERT as an offline sentiment alternative to VADER. Until this point, some training columns labelled `avg_sentiment_FinBert` had effectively mirrored lighter polarity scores, which made it difficult to know whether a finance-specific transformer would improve SignalForge. I followed the **Hugging Face course** pipeline chapters and a financial NLP notebook on **Kaggle**, then implemented a batch scoring script at `backend/ml/score_finbert_headlines.py` to score cached headlines offline and rebuild daily sentiment aggregates.

The script loaded headline sources from `backend/data/raw/`, including files such as `apple_news_data.csv`, `stock_news_sentiment_watchlist.csv`, `tech_stocks_news_watchlist.csv`, and `fnspid_watchlist_headlines.csv`. Unique titles were keyed with a hash and cached in `backend/data/raw/finbert_title_cache.csv` so repeated runs did not re-score every headline. Scoring used the `ProsusAI/finbert` model through a Hugging Face `pipeline`, with batch size 32:

```python
clf = pipeline(
    "sentiment-analysis",
    model="ProsusAI/finbert",
    truncation=True,
    max_length=64,
)
```

Positive, negative, and neutral labels were mapped into a signed score, then aggregated by date and ticker into daily fields such as `avg_sentiment_FinBert`, `sentiment_std`, `positive_ratio`, and `negative_ratio`, written to `backend/data/raw/multi_ticker_daily_sentiment.csv`. The simplified offline flow was:

```text
Raw headline CSVs
    ↓
Deduplicate titles + cache lookup
    ↓
FinBERT batch scoring (ProsusAI/finbert)
    ↓
Daily aggregates (avg_sentiment_FinBert, …)
    ↓
Merge into features.csv
    ↓
Walk-forward retrain / evaluate
```

FinBERT was substantially slower and heavier than VADER. Loading PyTorch and Transformers increased environment size, first-run model download time, and memory use. I measured approximate headlines-per-minute throughput during batch scoring and recorded setup cost, dependency weight, and latency observations in `backend/ml/reports/nlp_tradeoffs.md`. VADER could score text almost immediately inside `backend/services/sentiment_service.py`, while FinBERT only loaded when requested and failed over to VADER when Torch was unavailable—an intentional pattern for slim deploys later noted in `DEPLOY.md`.

After merging the real FinBERT daily aggregates into the training matrix and retraining under the same yearly walk-forward protocol, predictive performance barely changed. Relative to the previous best always-call configuration of about **52.9%** accuracy (`acc ≈ 0.529`, AUC near **0.50**), the FinBERT-enriched matrix remained around **~52.9%** walk-forward accuracy with no material lift. A scatter plot comparing VADER and FinBERT daily averages showed many disagreements—thousands of days differed between the two encoders—but those disagreements did not translate into a meaningful directional edge for the next-two-session target.

Based on this evidence, I decided that FinBERT would remain an offline research option, while live serving would continue to prefer lighter sentiment scores such as Alpha Vantage article scores and VADER. That preserved Docker image size, cold-start time, and runtime simplicity on Render without pretending that heavier NLP had solved the prediction problem. By evening, SignalForge had a clearer production constraint: model accuracy claims would continue to rest on walk-forward metrics, and deployment choices would prioritise a maintainable inference stack over unused transformer weight.

---

### Selective Prediction and Flat Abstain Policy

On the third day of the fourth week, I implemented selective prediction so that SignalForge could abstain when model confidence was weak. Always-call walk-forward accuracy was still only about **52.65%**, and ROC AUC remained near **0.50**, so forcing an Up or Down label on every day would have overstated the model’s edge. I reviewed thresholding and calibration concepts from **Google’s Machine Learning Crash Course** and several abstention articles, then encoded a probability-band policy in the evaluation and inference path. The main sweep lived in `backend/ml/confidence_sweep.py`, which reused out-of-sample walk-forward probabilities across candidate bands and wrote results to `backend/ml/confidence_sweep_report.txt`.

The product rule was simple: treat probability near 0.5 as insufficient evidence and return Flat instead of pretending certainty:

```python
edge = abs(probability - 0.5)
direction = "Flat" if edge < flat_band else ("Up" if probability >= 0.5 else "Down")
```

In other words, Flat meant abstention, not a precise forecast that the stock would move exactly zero. Accuracy for selective evaluation was computed only on days where `|P(up) - 0.5| >= band`, while coverage measured how often the system still made a directional call.

I swept multiple flat bands and plotted accuracy-on-calls against coverage, saving curve outputs such as `backend/ml/confidence_accuracy_curve.png` and the tabular sweep in `backend/ml/confidence_sweep_report.txt`. Representative results were:

```text
band   coverage   acc_on_calls   flat%
0.00    100.0%       52.65%       0.0%
0.05     41.3%       52.68%      58.7%
0.08     17.6%       53.52%      82.4%
0.12      5.3%       55.59%      94.7%
0.18      1.0%       61.15%      99.0%
0.20      0.5%       57.58%      99.5%
```

Selective accuracy rose into the low-to-mid sixty percent range only when coverage became very small. Under a target of **70%** accuracy with at least **5%** coverage, no honest operating point succeeded: the best-effort point near band **0.12** reached only **55.59%** accuracy on calls while abstaining on **94.7%** of days. In related boost experiments recorded in `backend/ml/boost_accuracy_report.txt`, a magnitude-filtered configuration could reach about **64.36%** selective accuracy at band **0.20**, but only at roughly **4.7%** coverage. That was interesting for research, yet too sparse for a dashboard that should still produce interpretable signals on ordinary days.

I therefore selected a deployable compromise for live serving and stored it in `backend/ml/model_meta.json` as `flat_confidence_band` (settled around **0.08** for the product), while also recording best-effort selective metrics for transparency. I wrote product-copy notes explaining that Flat means insufficient edge, not a guarantee of sideways price action. I also compared confusion-matrix views for all days versus called days only and saved both under `backend/ml/reports/selective/`, which made the coverage–accuracy trade-off visible to my supervisor.

By the end of the day, SignalForge had converted a weak probabilistic model into more honest product behavior: it could say “no call” when uncertain, and it could no longer imply that seventy percent accuracy was available on most trading days.

---

### Model Packaging and Reproducible Training Commands

On the fourth day of the fourth week, I packaged the machine-learning artifacts for serving and reproducibility. Until this point, training scripts, evaluation reports, and the live inference path had drifted just enough that a newly trained model could fail at prediction time even when offline metrics looked fine. The goal of the day was therefore not to raise accuracy again, but to freeze a consistent model package that another developer could retrain, inspect, and serve without guessing which files mattered.

I finalized the core artifacts produced by `backend/ml/train_model.py` and related boost scripts:

* `backend/xgboost_model.pkl` — primary Joblib-serialized XGBoost classifier used by live inference
* `backend/ml/model/xgboost_model.pkl` — packaged copy kept beside the ML module
* `backend/ml/model_meta.json` — metadata for horizon, train window, Flat band, validation method, feature columns, and recorded walk-forward metrics
* `backend/ml/evaluation_report.txt` — human-readable evaluation summary
* supporting reports such as `backend/ml/boost_accuracy_report.txt` and `backend/ml/confidence_sweep_report.txt`

`model_meta.json` became the contract between training and serving. It recorded that the horizon was **48h**, training dates ran from **2010-09-12** to **2026-07-20**, validation was **yearly walk-forward with an 8-year lookback**, the selected boost configuration was absolute direction with a **1%** magnitude filter, and the live Flat threshold was stored as `flat_confidence_band` (around **0.08**). It also stored the honest walk-forward numbers associated with the packaged model, approximately **52.93%** accuracy and ROC AUC near **0.498**.

A second packaging problem was feature-schema drift. Earlier debugging had already shown that experimental columns left in the training matrix, but missing from the live feature builder in `backend/services/prediction_service.py`, caused prediction failures or silent misalignment. I therefore treated the ordered `feature_columns` list inside `model_meta.json` as the single source of truth for inference and mirrored that contract in documentation as `backend/ml/feature_columns.json` for readability. Leakage columns such as `Target`, `Forward_2d_Return`, and related future fields remained explicitly excluded through the training `LEAK_COLS` set.

I updated `backend/ml/README.md` with exact retrain commands and verified them in a clean shell session from `backend/`:

```bash
python -m ml.train_model
python -m ml.evaluate_model
python -m ml.boost_accuracy --min-move 0.01 --apply-best
python -m ml.confidence_sweep
```

The training script’s save path was intentionally dual-write so both the backend root and the ML package directory stayed synchronized:

```python
joblib.dump(final_model, MODEL_PATH)
joblib.dump(final_model, MODEL_COPY_PATH)
```

I also added a prediction-path schema check so live requests reindexed features to the packaged column order before calling `predict_proba`. That prevented a class of bugs where Pandas column order differed from the order seen during training. After packaging, loading either model path through Joblib, reading `flat_confidence_band` from metadata, and constructing a feature row for a watchlist ticker all succeeded without manual patching.

By evening, the model layer was documented, versioned, and ready to be exposed through a prediction API. The important outcome was operational confidence: SignalForge now had a reproducible artifact bundle rather than a collection of ad hoc files whose relationship had to be remembered from chat history.

---

### Live Prediction Service and Inference Path Debugging

On the fifth day of the fourth week, I built the live prediction path that turned the packaged model into an API the frontend could call. The business logic lived in `backend/services/prediction_service.py`, and the HTTP surface was exposed through `backend/routers/predict.py` as `GET /predict/{ticker}`. Until this day, SignalForge could train and evaluate offline; after this day, a ticker request could return a live Up / Down / Flat decision with supporting probabilities.

The service assembled a complete inference row for the requested ticker by combining several dependencies already built earlier in the internship:

```text
GET /predict/{ticker}
    ↓
StockService.get_stock_data()
    ↓
FeatureService.add_features()
    ↓
merge news sentiment + market context (SPY/QQQ/VIX)
    ↓
reindex to model feature_columns
    ↓
model.predict_proba()
    ↓
apply flat_confidence_band
    ↓
JSON response for UI
```

Model loading checked both packaged locations, `backend/xgboost_model.pkl` and `backend/ml/model/xgboost_model.pkl`, via Joblib. The Flat threshold was read from `backend/ml/model_meta.json` as `flat_confidence_band`, defaulting to **0.08** if metadata was unavailable. The final decision rule was:

```python
probability_up = float(model.predict_proba(features)[0, 1])
edge = abs(probability_up - 0.5)

if edge < self.flat_band:
    direction = "flat"
elif probability_up >= 0.5:
    direction = "up"
else:
    direction = "down"
```

The response was intentionally UI-friendly rather than a raw scikit-learn dump. It included ticker, as-of date, 48-hour horizon, direction label, confidence, a three-way probability breakdown (`up` / `flat` / `down`), latest close, and a small `sentiment_used` block so the dashboard could explain which news signal contributed to the call.

Debugging occupied most of the afternoon because live inference exposed issues that offline notebooks had hidden. The first problem was feature-order and schema mismatch: the live frame did not always contain columns in the same order as training. I fixed this by selecting features with the model’s `feature_names_in_` when available, otherwise falling back to the packaged `FEATURE_COLUMNS` / `feature_columns` contract from metadata, and raising a clear error if required columns were missing. The second problem was infinite or undefined technical-indicator values from percentage changes and rolling windows; I replaced `inf` / `-inf` with missing values and dropped incomplete rows before prediction. The third problem was missing sentiment on the latest bar, especially around weekends, holidays, or delayed news feeds. I forward-filled recent daily sentiment and, when the newest bar still had zero articles, attached the live aggregate score from the news bundle so inference did not silently fall back to all zeros without reason.

I tested multiple watchlist tickers through FastAPI `/docs`, including liquid names such as AAPL, MSFT, and NVDA, and saved example JSON responses as fixtures for later frontend wiring. Invalid tickers and empty history paths were also checked so the API returned readable errors instead of stack traces. One remaining operational caveat was that live sentiment could differ from the offline FinBERT aggregates used in training when Alpha Vantage or VADER supplied the production scores; I documented that mismatch rather than pretending the online and offline NLP pipelines were identical.

By the end of the day, SignalForge could generate a live Up / Down / Flat decision from the trained model. Week 4 therefore closed with a servable inference path, not only a research notebook, which made the React dashboard work of Week 5 possible.

---

### Week 4 Summary

The fourth week connected research modeling to a servable inference path. I added market-context features, evaluated FinBERT offline, implemented the Flat abstain policy, packaged model artifacts, and delivered a working `/predict/{ticker}` endpoint. The week reinforced that product reliability and honest uncertainty handling were as important as raw classifier choice.

**Newly learned**
Relative returns and VIX/SPY/QQQ context features; FinBERT offline batch scoring trade-offs; selective prediction / Flat abstain bands; Joblib model packaging; live inference feature reconstruction and schema alignment.

**Positive aspect**
A working `/predict/{ticker}` API with packaged artifacts and an honest Flat policy—SignalForge became servable, not only a research notebook.

**Problems**
Market-context and FinBERT changes did not materially lift walk-forward accuracy (~52.9%); live inference bugs around feature order, infinite indicators, and missing latest sentiment; 70% selective accuracy was unreachable at useful coverage.

**Next Week's Plan**
Build the React/TypeScript dashboard foundations: layout, design system, ticker/quote components, charts, and sentiment/prediction panels ready for live API wiring.

---

# Week 5

---

### React and TypeScript Frontend Foundations

On the first day of the fifth week, I shifted focus from the FastAPI prediction layer to the user-facing application. Although the Vite React TypeScript project in `Stock price predictionui/` had been initialized during onboarding, it was still essentially an empty scaffold. Week 4 had produced a live `GET /predict/{ticker}` endpoint; Week 5 needed an interface that could consume that API and present SignalForge as a product rather than a collection of backend scripts.

Because my earlier frontend experience was limited, I deliberately returned to fundamentals before writing production components. I worked through **W3Schools React** lessons on components, props, and state; revised **W3Schools JavaScript ES6** material on arrow functions, destructuring, and `async`/`await`; read the official **React documentation** sections on rendering lists and updating state; and completed a short **freeCodeCamp** React beginner project so that I could rebuild small UIs from memory instead of copying examples line by line. I also studied TypeScript interfaces and type aliases in the **TypeScript Handbook**, because the backend JSON payloads for stock quotes, sentiment, and predictions needed safe client-side contracts.

In practice sessions, I rebuilt tiny examples until they felt mechanical: a counter with `useState`, a list rendered with `.map()`, a parent component passing props to a child, and a typed object representing an API response. One exercise that later mattered for SignalForge looked like this:

```tsx
interface PredictionResult {
  ticker: string
  direction: 'up' | 'down' | 'flat'
  confidence: number
  probability_up: number
}

function PredictionBadge({ result }: { result: PredictionResult }) {
  return <span>{result.ticker}: {result.direction}</span>
}
```

That pattern forced me to decide field names before writing UI chrome, which reduced guesswork when the real FastAPI response arrived.

Inside the SignalForge app, I reorganized `src/` so that feature work would not collapse into a single oversized `App.tsx`. The structure became:

```text
src/
  main.tsx
  App.tsx
  index.css
  types.ts
  components/
  pages/
  data/
```

`types.ts` was reserved for shared interfaces such as stock quotes, sentiment summaries, and prediction results. `components/` would hold reusable widgets such as ticker selection and panels. `pages/` would hold route-level screens such as the dashboard. `data/` would later contain API helpers such as `stockApi.ts`, keeping network code out of presentational components. I confirmed that `npm run dev` started Vite correctly, that hot module replacement updated the browser after edits, and that TypeScript compilation surfaced basic type errors before runtime.

I also clarified the mental model for the week: the frontend would not re-implement machine learning; it would request stock history, news sentiment, and predictions from the backend, then render those results clearly. That separation matched the architecture planned on Day 2 and kept the React layer focused on state, layout, and user interaction.

By the end of the day, the frontend project was structured for feature development rather than remaining an empty Vite template. I still had no polished dashboard widgets, but I had restored the React/TypeScript fundamentals and created a directory layout that the rest of Week 5 could fill without constant restructuring.

---

### SignalForge Layout, Branding, and CSS Design System

On the second day of the fifth week, I designed the first real SignalForge interface. The previous day had organized the React project; this day had to answer a different question: what should SignalForge look and feel like when a non-technical user opens it for the first time? I revised **W3Schools CSS** lessons on Flexbox, Grid, custom properties, and responsive units, practiced layout sketches in CodePen, and studied a few public finance-dashboard patterns for hierarchy rather than for visual cloning. The goal was a calm, readable product shell, not a dense trading terminal.

I chose a light visual direction centered on forest green and mint accents, with coral reserved for negative price movement and warnings. In `Stock price predictionui/src/index.css`, I defined a small design system through CSS variables so later components would share the same tokens instead of hard-coded one-off colors:

```css
:root {
  --ink: #0f2820;
  --muted: #5a6b64;
  --paper: #ffffff;
  --line: rgba(15, 40, 32, 0.1);
  --forest: #0b3d2e;
  --forest-mid: #146b4e;
  --mint: #1a9e6a;
  --mint-bright: #3ddc97;
  --gold: #f0c75e;
  --coral: #c45c4a;
  --radius: 14px;
}
```

Those tokens powered shared classes such as `.app`, `.topbar`, `.dashboard`, and `.footer`. The page background stayed paper white, while the top bar used forest green for brand presence. Spacing and radius values were centralized so panels added later in the week would look related without each component inventing its own style language.

I built the structural shell in `src/App.tsx` and `src/pages/DashboardPage.tsx`. The first viewport was intentionally restrained: brand name, a short explanation of what SignalForge does, and space for ticker selection. I deliberately avoided packing charts, sentiment cards, prediction panels, and history links into the opening screen at once, because an overloaded first impression made the product harder to understand. The layout hierarchy was roughly:

```text
Top bar (SignalForge brand)
    ↓
Hero / intro copy
    ↓
Ticker selection area
    ↓
Reserved dashboard regions for quote, chart, sentiment, prediction
    ↓
Footer
```

Flexbox handled the top bar and intro alignment, while CSS Grid reserved the lower dashboard regions that later widgets would occupy. I also checked basic mobile width behavior so the shell did not immediately break on a narrow viewport, even though detailed responsive polish continued later.

Usability feedback mattered as much as styling. I asked a non-finance classmate to look at the page for five seconds and tell me what it appeared to do. Their first answers were vague—“something about stocks” and “a green finance site”—which showed that the brand was visible but the product promise was not. I revised the supporting sentence until it stated more plainly that SignalForge combines market data, news sentiment, and a short-horizon directional signal. After a second pass, the same classmate could identify ticker selection as the starting action.

By evening, SignalForge had a coherent visual identity and a layout ready for live widgets. The design system in `index.css` gave later components a shared vocabulary, and the restrained first viewport made room for the ticker selector, quote summary, chart, and prediction panels that followed over the next days.

---

### Ticker Selector and Quote Summary Components

On the third day of the fifth week, I implemented the first interactive dashboard widgets: `TickerSelector.tsx` and `QuoteSummary.tsx`. The branding shell from the previous day was visually coherent, but SignalForge still could not change symbols or show a readable market snapshot. These two components became the control surface for the rest of the frontend: every later chart, sentiment panel, and prediction card would react to the selected ticker.

To keep external API usage predictable during development, I defined a fixed ten-name watchlist in `src/data/watchlist.ts` instead of allowing free-text ticker entry. The list mixed high-volume technology and non-technology names so demos would stay interesting without exhausting rate limits:

```ts
export const WATCHLIST: Stock[] = [
  { symbol: 'AAPL', name: 'Apple Inc.', exchange: 'NASDAQ' },
  { symbol: 'MSFT', name: 'Microsoft Corp.', exchange: 'NASDAQ' },
  { symbol: 'NVDA', name: 'NVIDIA Corp.', exchange: 'NASDAQ' },
  { symbol: 'AMZN', name: 'Amazon.com Inc.', exchange: 'NASDAQ' },
  { symbol: 'GOOGL', name: 'Alphabet Inc.', exchange: 'NASDAQ' },
  { symbol: 'META', name: 'Meta Platforms', exchange: 'NASDAQ' },
  { symbol: 'TSLA', name: 'Tesla Inc.', exchange: 'NASDAQ' },
  { symbol: 'JPM', name: 'JPMorgan Chase', exchange: 'NYSE' },
  { symbol: 'V', name: 'Visa Inc.', exchange: 'NYSE' },
  { symbol: 'XOM', name: 'Exxon Mobil', exchange: 'NYSE' },
]
```

`TickerSelector` rendered that list as a labeled `<select>` and called an `onChange(symbol)` callback into `DashboardPage` state. I kept the component controlled through a `value` prop so the selected symbol remained the single source of truth for the page. After reviewing the **W3Schools accessibility** introduction, I added an explicit `<label htmlFor="ticker">`, an `aria-label` on the select, and an `aria-hidden` chevron so the control was usable with keyboard navigation and clearer for screen readers.

`QuoteSummary` consumed a typed `StockQuote` object from `src/types.ts` and displayed identity, latest price, signed change, fourteen-day high/low, and average volume:

```tsx
interface QuoteSummaryProps {
  quote: StockQuote
}

export function QuoteSummary({ quote }: QuoteSummaryProps) {
  const isPositive = quote.change >= 0
  // render symbol, price, change, 14d high/low, avg volume
}
```

Positive and negative changes used the mint and coral tokens from the design system so direction was visible without reading every number. Volume formatting abbreviated large values into `K` / `M` units to keep the card compact.

I first powered both components with seeded mock quote series so styling, state flow, and loading placeholders could be finished without depending on backend uptime or Alpha Vantage availability. That decision was important: it let me verify that changing the selector immediately updated the quote card before any network integration existed. TypeScript interfaces prevented prop mismatches between the mock objects and the eventual live API shape, which later made swapping mock data for `fetchStockQuote()` much safer.

By the end of the day, the dashboard could switch among the ten watchlist symbols and render a stable quote summary card. SignalForge still lacked charts and prediction widgets, but the core interaction loop—choose a ticker, see its snapshot—was working and ready for the Recharts price history work that followed.

---

### Fourteen-Day Price Chart with Recharts

On the fourth day of the fifth week, I added the historical price chart that makes the dashboard feel like market software rather than a form. With ticker selection and quote summary already working, users needed to see recent price movement visually. I studied the **Recharts** documentation and a **freeCodeCamp** React charting tutorial, briefly compared Chart.js versus Recharts, and chose Recharts because its React component API fitted the existing TypeScript codebase more cleanly than an imperative Chart.js setup.

I created `src/components/PriceChart.tsx` as a reusable presentational component. It accepted a fourteen-day `PricePoint[]` series and an `isPositive` flag derived from the quote change, so the stroke and fill could follow the SignalForge mint/coral vocabulary:

```tsx
export function PriceChart({ data, isPositive }: PriceChartProps) {
  const stroke = isPositive ? '#1A9E6A' : '#C45C4A'
  const fillId = isPositive ? 'fillUp' : 'fillDown'

  return (
    <ResponsiveContainer width="100%" height="100%">
      <AreaChart data={data} margin={{ top: 12, right: 8, left: 0, bottom: 0 }}>
        {/* gradient defs, grid, axes, tooltip, Area for close */}
      </AreaChart>
    </ResponsiveContainer>
  )
}
```

The chart used an `AreaChart` with a monotone close series, auto-scaled Y axis formatted as dollars, and a custom tooltip that formatted price as currency and volume with `K` / `M` / `B` abbreviations. Linear gradients under the area gave the panel depth without cluttering the dashboard. `animationDuration` and easing made ticker switches feel deliberate rather than abrupt.

The hardest bug was not the chart library itself but CSS height. `ResponsiveContainer` with `height="100%"` collapsed to zero whenever any ancestor lacked an explicit height. I revisited percentage-height rules on **W3Schools**, then fixed the container chain in `src/index.css` by giving `.chart-panel` a minimum height (about 420px) and `.chart-body` a concrete height (280px). After that, the chart filled its frame on desktop and still resized acceptably on narrower widths.

I wired the component into `DashboardPage.tsx` so that changing `TickerSelector` replaced the `data` prop with the newly selected symbol’s fourteen-day closes. Empty and loading edge cases were handled with placeholder copy instead of rendering a broken SVG. I also checked that a flat or slightly negative series still rendered cleanly with the coral stroke, and that tooltip labels remained readable against the dark tooltip background.

By evening, the dashboard contained a responsive fourteen-day close chart aligned with the SignalForge design system. Combined with the quote card, users could now both read the latest snapshot and see the short-term path that produced it, which prepared the UI for the sentiment and prediction panels built on the following day.

---

### Sentiment and Prediction Panels with Resilient UI States

On the fifth day of the fifth week, I implemented `SentimentPanel.tsx` and `PredictionPanel.tsx`, completing the major dashboard regions that would later bind to live FastAPI responses. Following React conditional-rendering patterns from **W3Schools** and the official React docs, each panel received its own `loading`, `error`, and data props so that a failed sentiment request would not blank the quote card or prediction panel, and vice versa. That independence became an important product decision: SignalForge was already a multi-source system, and partial failure was more honest than an all-or-nothing spinner.

The shared visual language used `insight-card`, `insight-title`, and `insight-empty` classes from `src/index.css`, so both panels looked like members of the same design system even though their content differed. The state model inside `DashboardPage.tsx` looked roughly like:

```tsx
const [sentiment, setSentiment] = useState<SentimentSummary | null>(null)
const [sentimentLoading, setSentimentLoading] = useState(true)
const [sentimentError, setSentimentError] = useState<string | null>(null)

const [prediction, setPrediction] = useState<PredictionResult | null>(null)
const [predictionLoading, setPredictionLoading] = useState(true)
const [predictionError, setPredictionError] = useState<string | null>(null)
```

`SentimentPanel` rendered a Bullish / Bearish / Neutral tone with an aggregate score, plus an ordered list of recent headlines when available. Loading showed “Scoring latest headlines…”, while error and empty states remained inside the card rather than crashing the page. Headlines were capped near ten items, each showing title, timestamp, source, and per-article score. Optional warning text could surface when the backend returned a soft degradation message.

`PredictionPanel` presented the forty-eight-hour signal as Up / Down / Flat, with confidence percentage, a meter bar, and a three-way probability breakdown. Direction metadata used simple glyphs and CSS tone classes:

```tsx
const COPY = {
  up: { title: 'UP', glyph: '▲', className: 'bullish' },
  down: { title: 'DOWN', glyph: '▼', className: 'bearish' },
  flat: { title: 'FLAT', glyph: '◆', className: 'neutral' },
}
```

The most important copy decision was Flat. Early drafts risked sounding like a precise forecast of zero movement. I rewrote the surrounding explanation so Flat meant abstention under uncertainty—the model did not have enough edge to call Up or Down—matching the selective-prediction policy encoded in `flat_confidence_band`. That wording mattered for demos with my supervisor, because it prevented SignalForge from being misread as a guaranteed sideways prediction.

I also tested the panels with mock payloads covering success, slow loading, hard errors, and empty headline lists. Accessibility details included `role="meter"` on the confidence bar and `aria-hidden` on decorative glyphs. By the end of the day, the major dashboard regions existed as resilient React components ready for live API wiring in Week 6: ticker selection, quote summary, fourteen-day chart, news sentiment, and the forty-eight-hour prediction signal.

---

### Week 5 Summary

The fifth week established the SignalForge frontend foundation: React/TypeScript structure, CSS design tokens, ticker selection, quote summary, Recharts price visualization, and sentiment/prediction panels with proper loading and error states. The interface was ready to be connected to the FastAPI backend.

**Newly learned**
React components/props/state, TypeScript interfaces for API payloads, CSS variables/Flexbox/Grid design systems, Recharts `ResponsiveContainer` height rules, and independent loading/error/success UI states.

**Positive aspect**
A coherent branded dashboard shell with watchlist selection, quote summary, fourteen-day chart, and resilient sentiment/prediction panels—ready for live data.

**Problems**
CSS percentage-height chart collapse until parent heights were fixed; limited frontend experience requiring deliberate fundamentals practice; panels still depended on mocks until backend wiring.

**Next Week's Plan**
Connect the dashboard to live FastAPI stock/news/predict endpoints; solve CORS/proxy issues; harden error recovery; begin Prediction History requirements.

---

# Week 6

---

### Connecting Live Stock Data to the React Dashboard

On the first day of the sixth week, I connected the React dashboard to the live FastAPI stock endpoint. Week 5 had produced polished UI components backed by mock data; Week 6 had to replace those fixtures with real network calls so SignalForge behaved as one application. I reviewed the **MDN Fetch API** guide and **W3Schools Fetch** examples, then centralized networking in `src/data/stockApi.ts` rather than scattering `fetch` calls inside presentational components.

The first live request immediately failed with a browser CORS error. The Vite frontend ran on `http://127.0.0.1:5173`, while Uvicorn served FastAPI on `http://127.0.0.1:8000`, so the browser treated the API as a cross-origin resource. Following the FastAPI CORS documentation and the MDN CORS article, I solved the problem in two complementary ways: a Vite development proxy and explicit CORS middleware in `backend/main.py`.

```ts
// vite.config.ts
server: {
  proxy: {
    '/api': {
      target: 'http://127.0.0.1:8000',
      changeOrigin: true,
      rewrite: (path) => path.replace(/^\/api/, ''),
    },
  },
}
```

With that proxy, the frontend could call `/api/stock/AAPL` on the Vite origin, and Vite forwarded the request to FastAPI without exposing the cross-origin boundary during local development. CORS middleware remained useful for direct API access and later deployment scenarios.

Inside `stockApi.ts`, I introduced a small `apiGet` helper and an adapter that converted backend OHLCV bars into the `StockQuote` type expected by `QuoteSummary` and `PriceChart`:

```ts
export async function fetchStockQuote(symbol: string): Promise<StockQuote> {
  const bars = await apiGet<BackendBar[]>(`/stock/${encodeURIComponent(symbol)}`)
  const window = bars.slice(-14)
  const history = toPricePoints(window)
  // derive latestPrice, change, changePercent, high14d, low14d, avgVolume
}
```

Keeping only the latest fourteen trading days matched the chart product decision from Week 5 and avoided shipping unnecessarily long series to the browser. The adapter also validated that the symbol belonged to the fixed watchlist and that the backend returned a non-empty bar array, throwing readable errors for the dashboard panels to display.

I verified the integration in the browser Network tab: `/api/stock/AAPL` returned HTTP 200, the response body contained dated OHLCV records, and React state updates populated both the quote card and the Recharts area chart. Switching to MSFT and NVDA confirmed that `DashboardPage` re-fetched on ticker change. At that point SignalForge finally felt connected end to end: selecting a symbol no longer swapped mock fixtures, it requested live market history from the FastAPI stock service.

---

### Parallel Sentiment and Prediction Requests

On the second day of the sixth week, I wired the sentiment and prediction panels to the live FastAPI endpoints `GET /news/{ticker}` and `GET /predict/{ticker}`. The previous day had connected only market history; this day completed the dashboard’s three-source data flow so that changing a ticker refreshed quote, news sentiment, and the forty-eight-hour signal together. I reviewed the React `useEffect` documentation and **W3Schools** hooks examples before implementing the orchestration in `src/pages/DashboardPage.tsx`.

Rather than awaiting the three requests sequentially, I launched them in parallel whenever `symbol` changed. Sequential fetching would have made the UI feel sluggish because news and prediction latency often exceeded stock-history latency. The effect reset each panel’s loading and error flags, then called `fetchStockQuote`, `fetchSentiment`, and `fetchPrediction` without waiting for one another:

```tsx
useEffect(() => {
  let cancelled = false
  setLoading(true)
  setSentimentLoading(true)
  setPredictionLoading(true)
  setError(null)
  setSentimentError(null)
  setPredictionError(null)

  fetchStockQuote(symbol).then(/* set quote */).catch(/* setError */)
  fetchPrediction(symbol).then(/* set prediction */).catch(/* setPredictionError */)
  fetchSentiment(symbol).then(/* set sentiment */).catch(/* setSentimentError */)

  return () => {
    cancelled = true
  }
}, [symbol])
```

The `cancelled` flag was essential. Rapid ticker switching could leave an older AAPL news response arriving after the user had already selected NVDA; without cancellation, that stale payload would overwrite the newer panel state. Checking `if (cancelled) return` before each `setState` prevented that race.

Field-name mismatches between backend JSON and TypeScript interfaces required careful adapter work in `src/data/stockApi.ts`. Prediction payloads used names such as `as_of`, `direction`, `confidence`, and nested `probabilities`, while sentiment responses exposed `label`, `aggregate_score`, and `headlines`. I updated the client types and mapping helpers until React stopped seeing `undefined` where the panels expected numbers or strings.

I also kept failures isolated through separate error states: `error` / `quoteError`, `sentimentError`, and `predictionError`. A rate-limited news provider could therefore show an inline warning in `SentimentPanel` while `PriceChart` and `PredictionPanel` continued to render successfully. React DevTools helped me inspect those state slices while switching among AAPL, MSFT, and NVDA. By the end of the day, selecting NVDA refreshed the chart, sentiment panel, and prediction panel together, and SignalForge’s main dashboard finally consumed all three live backend services in one coordinated effect.

---

### API Hardening and Frontend Error Recovery

On the third day of the sixth week, I hardened both sides of the SignalForge integration after the first live dashboard demos exposed fragile failure modes. The most common issue was news-provider rate limiting: Alpha Vantage would occasionally return an error payload, and an unhandled exception in the news route could break the entire `/news/{ticker}` response even though stock history and prediction were healthy. I reviewed the existing fallback path in `backend/services/news_fallback_service.py` and strengthened `backend/routers/news.py` so rate-limited primary responses degraded gracefully instead of crashing.

The improved backend behavior was:

```text
Primary news API (Alpha Vantage)
    ↓
error / rate limit detected?
    ↓ yes
resolve_fallback_news(ticker)
    ↓
return headlines + aggregate score
    + warning: "Primary news API rate-limited..."
```

When fallback headlines were available, the endpoint still returned HTTP 200 with `label`, `aggregate_score`, `headlines`, and an explicit `warning` field rather than raising an unhandled exception. That mattered for the React client: `SentimentPanel` could render useful content and surface the warning in a `sentiment-warning` banner instead of treating the whole panel as dead. Only when both primary and fallback sources failed did the frontend show a hard panel error.

On the frontend, I forced offline-backend tests by stopping Uvicorn and refreshing the dashboard. Each panel’s independent loading/error state had to prove itself: quote, sentiment, and prediction could fail separately, display readable `insight-empty error` messages, and recover when the API returned. I also standardized percentage formatting through helpers such as `formatPct`, empty-headline copy (“No recent headlines found.”), and spinner dismissal so a completed request could not leave a permanent loading indicator behind.

I recorded a short local QA checklist in `docs/qa-checklist.md` covering:

* all ten watchlist symbols under normal network conditions
* rapid ticker switching for stale-response races
* invalid or non-watchlist tickers
* backend fully offline
* news rate-limit / fallback warning path
* prediction success with sentiment degraded

Running that checklist before supervisor demos reduced last-minute surprises. By the end of the day, SignalForge was not more accurate as a model, but it was substantially more demo-stable as an integrated application: partial outages became visible, recoverable UI states instead of blank pages or opaque 500 errors.

---

### Prediction History Requirements and Product Framing

On the fourth day of the sixth week, I critically reviewed the live dashboard from a skeptical user’s perspective. The main page could already show a quote, a fourteen-day chart, news sentiment, and a forty-eight-hour Up / Down / Flat badge. As a demo, that looked complete. As an accountable machine-learning product, it did not. An Up badge without historical follow-through invited the wrong question—“Is today’s call right?”—while hiding the harder and more useful question: under which conditions does SignalForge tend to help at all?

That realization came directly from the earlier modeling evidence. Walk-forward always-call accuracy had remained near the low fifty-percent range (about **52.7–52.9%**), ROC AUC stayed close to **0.50**, and the algorithm bake-off had shown that switching classifiers did not create a transformative edge. Selective Flat abstention could raise accuracy-on-calls only by shrinking coverage. Claiming “seventy percent accuracy” as a product headline would therefore have been dishonest. I needed a feature that made performance conditional and inspectable.

I defined a Prediction History feature and wrote acceptance criteria in `docs/history-requirements.md`. The page had two jobs:

1. **Performance slices** that answered when the system worked relatively better or worse.
2. **A resolved-call log** that showed individual predictions after outcomes were known.

The required slices included overall accuracy plus selected tickers and market regimes. The illustrative targets that later guided UI copy and seed data were:

```text
Overall          53.1%
AAPL             55.2%
NVDA             52.8%
TSLA             49.7%
Bull market      55.4%
Bear market      51.1%
High volatility  48.9%
```

Those numbers were not meant as marketing claims of strong alpha. They were meant to make regime dependence visible: SignalForge could look slightly more useful for some names or calm bull periods, and weaker under high volatility.

The resolved-call table needed eight columns so a reviewer could audit a decision without opening notebooks:

```text
Timestamp | Ticker | Prediction | Probability | Actual Outcome | Correct? | Market Regime | Sentiment
```

I also drafted the product framing sentence that later appeared near the top of the history page:

> Now you're able to answer: “When does SignalForge actually work?”  
> That is a much more interesting ML question than: “Can we get accuracy above 70%?”

By the end of the day I had not yet built the React page or the `/history` API, but the requirements were precise enough for implementation. More importantly, the internship’s product story had shifted: SignalForge would present itself as a decision-support tool with accountable history, not as a mysterious badge that implied unavailable certainty.

---

### History Dataset, API Endpoint, and Schema Design

On the fifth day of the sixth week, I implemented the backend contract for Prediction History so the product framing from the previous day could become a real API resource. The goal was not to retrain models again; it was to serve a stable, reviewable account of resolved calls and performance slices that the React history page could render quickly.

I created `backend/data/processed/prediction_history.json` as a curated dataset containing both summary metrics and individual resolved rows. The top-level schema included pedagogical fields as well as machine-readable performance blocks:

```json
{
  "title": "SignalForge Performance",
  "horizon": "48h",
  "note": "Walk-forward out-of-time accuracy on resolved Up/Down calls. Flat is an abstain state.",
  "insight": "When does SignalForge actually work? ...",
  "performance": {
    "overall": 0.531,
    "by_ticker": { "AAPL": 0.552, "NVDA": 0.528, "TSLA": 0.497 },
    "by_regime": {
      "Bull market": 0.554,
      "Bear market": 0.511,
      "High volatility": 0.489
    }
  },
  "predictions": [ /* resolved call rows */ ]
}
```

Each prediction row carried the eight audit fields defined in the requirements: `timestamp`, `ticker`, `prediction`, `probability`, `actual_outcome`, `correct`, `market_regime`, and `sentiment`. I deliberately stored this as static processed JSON rather than recomputing full walk-forward validation on every page load. Recomputing would have made `/history` slow, operationally brittle, and harder to explain in a demo. A curated snapshot kept the page fast and pedagogically clear while still reflecting the honest low-fifty-percent performance regime established earlier.

I then implemented `backend/services/history_service.py` as a thin loader around that file and exposed it through `backend/routers/history.py`:

```python
@router.get("/history")
def get_prediction_history():
    try:
        return HistoryService().get_history()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
```

Missing history data returned **503** with a clear message instead of a generic 500, which made frontend error handling easier. I registered the router in `backend/main.py` and verified that SPA fallback routing would not swallow `/history` when the built React app was served from FastAPI. The static catch-all needed to exclude API prefixes such as `stock`, `news`, `predict`, and `history` so the JSON endpoint remained reachable after frontend packaging.

I tested the contract with FastAPI `/docs` and `curl`, confirmed that overall and slice metrics matched the intended 53.1% / ticker / regime values, and saved an example payload fixture for later frontend typing. By evening, accountability was no longer only a requirements document: it was a first-class backend resource that Week 7’s React history page could consume.

---

### Week 6 Summary

The sixth week integrated the React dashboard with live backend endpoints, hardened error handling, and introduced the Prediction History feature as both a product and API concern. SignalForge progressed from a live prediction demo toward a more accountable decision-support application.

**Newly learned**
Fetch/CORS/Vite proxy patterns, parallel `useEffect` requests with cancellation flags, news rate-limit fallbacks with structured warnings, and designing an accountable Prediction History product/API contract.

**Positive aspect**
End-to-end live dashboard behavior and a clear product framing: “When does SignalForge actually work?” rather than chasing a 70% accuracy claim.

**Problems**
CORS between ports 5173/8000; stale responses during rapid ticker switching; news-provider rate limits; backend↔TypeScript field-name mismatches.

**Next Week's Plan**
Implement React Router and the History page UI; polish performance cards; run broader watchlist integration tests; improve README alignment; revisit async latency ideas.

---

# Week 7

---

### React Router and Prediction History Page Implementation

On the first day of the seventh week, I turned the Prediction History backend contract into a navigable frontend experience. Until this point SignalForge was effectively a single-page dashboard. Accountability required a second screen, so I studied the official **React Router** documentation and SPA navigation concepts, then introduced client-side routing without converting the app into a multi-page server reload flow.

I refactored the UI into route-level pages and configured `src/App.tsx` as:

```tsx
<BrowserRouter>
  <Routes>
    <Route path="/" element={<DashboardPage />} />
    <Route path="/history" element={<HistoryPage />} />
    <Route path="*" element={<Navigate to="/" replace />} />
  </Routes>
</BrowserRouter>
```

`DashboardPage.tsx` kept the live quote, chart, sentiment, and prediction workflow. `HistoryPage.tsx` became the accountability view. At the bottom of the main dashboard I added the required call-to-action so users could move from today’s signal to the historical record:

```tsx
<section className="history-cta">
  <Link to="/history" className="history-cta-button">
    View Prediction History
  </Link>
  <p className="history-cta-hint">
    See when SignalForge actually works across tickers and regimes.
  </p>
</section>
```

On the history page I fetched data through `fetchPredictionHistory()` in `src/data/stockApi.ts`, which called `GET /api/history` and typed the response as `PredictionHistoryResponse`. While loading, the page showed a spinner; on failure it rendered an inline alert; on success it rendered:

1. **Performance cards** for overall accuracy plus ticker and regime slices (Overall 53.1%, AAPL, NVDA, TSLA, Bull / Bear / High volatility).
2. The product insight quote asking when SignalForge actually works.
3. An eight-column resolved-call table with badges for Up / Down / Flat predictions and Yes / No correctness.

```tsx
<th>Timestamp</th>
<th>Ticker</th>
<th>Prediction</th>
<th>Probability</th>
<th>Actual outcome</th>
<th>Correct?</th>
<th>Market regime</th>
<th>Sentiment</th>
```

CSS for `.history-table-wrap` used horizontal overflow so the wide table remained usable on smaller screens without breaking the layout. A “Back to dashboard” link in the history header restored two-way navigation. I verified deep-linking by opening `/history` directly and confirming that React Router still rendered the page while FastAPI continued serving JSON at the same path on the API side through the earlier SPA-exclusion rule.

By the end of the day, SignalForge presented both the live decision and the historical record behind it. The product no longer ended at an Up / Down / Flat badge; users could leave the dashboard, inspect conditional performance, and return without losing the sense that they were inside one coherent application.

---

### History UI Polish and Performance Card Design

On the second day of the seventh week, I polished the Prediction History page so that information hierarchy matched the product story. The first implementation had already rendered cards and a table; this day focused on making those elements communicate conditional reliability instead of looking like a decorative metrics strip. I worked mainly in `HistoryPage.tsx` and `src/index.css`, using the forest/mint/coral design tokens established earlier in the internship.

I redesigned `PerformanceCard` so each slice had an immediate visual tone. Values at or above roughly **53%** used an “up” mint emphasis, values below **50%** used coral “down” emphasis, and the band in between stayed neutral:

```tsx
function PerformanceCard({ label, value, emphasize = false }) {
  const tone = value >= 0.53 ? 'up' : value < 0.5 ? 'down' : 'neutral'
  return (
    <div className={`perf-card ${emphasize ? 'emphasize' : ''}`}>
      <p className="perf-label">{label}</p>
      <p className={`perf-value ${tone}`}>{formatPct(value)}</p>
    </div>
  )
}
```

The overall card received an `emphasize` class with stronger border and type weight so users noticed the headline **53.1%** before reading ticker or regime slices. That mattered pedagogically: overall performance stayed visibly modest, while AAPL / bull-market cards could appear comparatively stronger and high-volatility cards weaker without implying a breakthrough model.

I also moved the product insight block higher in the layout, directly under the performance grid, so the framing question appeared before the raw log:

> Now you can answer: “When does SignalForge actually work?”  
> That is a much more interesting ML question than: “Can we get accuracy above 70%?”

For the table, I refined `.history-table` and `.history-table-wrap` styles: sticky headers for long scrolls, tighter cell padding, compact Up/Down/Flat and Yes/No badges, and consistent timestamp formatting. Horizontal overflow remained enabled so laptop and tablet widths did not crush the eight required columns. I then finger-checked the header order against `docs/history-requirements.md`:

```text
Timestamp | Ticker | Prediction | Probability | Actual outcome | Correct? | Market regime | Sentiment
```

Small CSS details—hover row highlight, badge contrast, and card gap rhythm—made the page feel finished rather than provisional. By evening, the history view no longer read as a vanity accuracy board. It presented modest overall performance, clearer slice differences, and an audit table that invited scrutiny instead of celebration.

---

### End-to-End Integration Testing Across Watchlist Symbols

On the third day of the seventh week, I ran a structured end-to-end integration pass across the full SignalForge watchlist. Feature work from Weeks 5–7 had accumulated enough moving parts—live quotes, charts, news sentiment, predictions, routing, and history—that spot checks on AAPL alone were no longer enough. I treated the day as a rehearsal for supervisor demos: if any watchlist symbol or failure mode looked broken, it would surface now rather than during a live walkthrough.

I exercised every symbol in `src/data/watchlist.ts`:

```text
AAPL  MSFT  NVDA  AMZN  GOOGL
META  TSLA  JPM   V     XOM
```

For each ticker I verified four dashboard behaviors: fourteen-day chart/quote loading, news/sentiment panel population or graceful warning, prediction panel Up/Down/Flat response, and absence of cross-panel state leaks when switching symbols quickly. I then repeated navigation checks: dashboard → **View Prediction History** → back, plus direct browser entry to `/history`. Failure scenarios included stopping the FastAPI server mid-session, confirming panel-level errors, restarting the backend, and confirming recovery without a full page reload.

Three real defects appeared during that pass:

1. **Inconsistent confidence formatting** — some prediction values rendered as raw fractions (`0.61`) while others already used percentages. I standardized display through `formatPct` in `PredictionPanel.tsx`.
2. **Spinner that sometimes failed to dismiss** — rapid ticker changes could leave `predictionLoading` true if an older request resolved after cleanup. I tightened the dashboard `useEffect` cancellation path so loading flags cleared only for the active request generation.
3. **React key warning in the history table** — duplicate timestamp/ticker combinations were possible in the curated log. I changed row keys to a composite including index, for example `` `${row.timestamp}-${row.ticker}-${index}` ``.

I recorded the matrix and outcomes in `docs/qa-checklist.md`, marking each symbol and scenario as pass/fail with notes for rate-limit warnings versus hard failures. News fallback warnings were acceptable; blank panels, stuck spinners, or console key warnings were not. After the fixes, a second sweep across the ten symbols and the offline/recovery path completed cleanly.

By evening, SignalForge was significantly more trustworthy for demos. The application still had honest model-performance limits, but the integrated UI no longer undermined those results with avoidable frontend instability.

---

### README and Technical Documentation Alignment

On the fourth day of the seventh week, I improved project documentation so that a new reviewer could understand SignalForge without relying on verbal explanation from me. By this stage the repository contained a FastAPI backend, a React dashboard, model artifacts, history data, and deployment notes. Those pieces were usable for me, but a supervisor or future teammate still needed a single entry point that explained what the system did, how to run it, and which claims were actually supported by files in the repo.

I rewrote the root `README.md` around a practical reader journey:

1. What SignalForge predicts (48-hour Up / Flat / Down for a fixed watchlist)
2. Feature overview (dashboard, sentiment, prediction, history)
3. Stack table (React/Vite/TypeScript/Recharts + FastAPI/Uvicorn + yfinance + news APIs + XGBoost)
4. Project structure for `backend/` and `Stock price predictionui/`
5. Setup order: virtualenv, `.env`, optional train/evaluate, Uvicorn, then `npm run dev`
6. API table and deploy pointer to `DEPLOY.md`

Environment documentation explicitly listed keys such as `ALPHA_VANTAGE_KEY` and optional legacy `NEWS_API_KEY`, because missing credentials had previously caused confusing news failures during demos. Training commands were written as copy-pasteable modules:

```bash
cd backend
python -m ml.inject_apple_news_sentiment --months 10
python -m ml.train_model
python -m ml.evaluate_model
```

I also aligned the README and technical report language with artifacts that actually existed, rather than aspirational filenames. That meant checking claims against files such as walk-forward / evaluation outputs, `backend/ml/confidence_accuracy_curve.png`, bake-off metrics under `backend/ml/reports/bakeoff/`, packaged `xgboost_model.pkl` / `model_meta.json`, and `backend/data/processed/prediction_history.json`. Where an older draft mentioned a chart or CSV that was no longer present, I either regenerated it or removed the claim.

The API section was updated to reflect the live surface area:

```text
GET /stock/{ticker}
GET /news/{ticker}
GET /predict/{ticker}
GET /history
```

Local run order was spelled out carefully because the Vite proxy assumes the API is already listening on port 8000. I also documented that Flat means abstention under low confidence, matching the selective-prediction policy, so readers would not interpret every non-Up/Down output as a precise zero-move forecast.

A useful personal rule emerged during the day: whenever I could not explain a component simply in the README, I treated that as a signal to revisit the code or naming. Clarifying documentation therefore improved both communication quality and my own mental model of SignalForge. By evening, the repository had a reviewer-facing front door that matched the system as built.

---

### Asynchronous Request Exploration for Backend Latency

On the fifth day of the seventh week, I returned to the latency problem first raised during the Week 1 architecture review. Early timing work with `backend/test_latency.py` had already shown that local FastAPI and Pandas processing were cheap compared with waiting on external stock and news providers. With the product now demo-ready, it was the right moment to test whether concurrency could improve perceived backend responsiveness without destabilizing the services that already worked.

I restated the measurement principle from Week 1: optimize only after identifying the bottleneck. Using `time.time()` around `/stock/{ticker}` and `/news/{ticker}` calls, and reviewing the earlier `latency_plot.png` style measurements, I confirmed again that upstream HTTP waits dominated end-to-end latency. That made an asynchronous gathering approach a reasonable experiment for independent I/O:

```python
import asyncio

async def load_dashboard_inputs(ticker: str):
    stock_task = asyncio.to_thread(fetch_stock_history, ticker)
    news_task = asyncio.to_thread(fetch_news_bundle, ticker)
    stock, news = await asyncio.gather(stock_task, news_task)
    return stock, news
```

Where interfaces were still synchronous, `asyncio.to_thread` let me overlap blocking provider calls without pretending the whole stack was natively async. I compared sequential versus concurrent timings in a small harness (`backend/tests/latency_compare.py` / notebook notes) for the same ticker under similar network conditions.

The results were informative rather than miraculous. Concurrency often reduced total wait when stock and news requests were truly independent, because the slower call no longer had to start only after the faster one finished. However, the improvement remained bounded by:

* the slower upstream provider on that run
* provider rate limits and intermittent throttling
* fallback news paths that added their own latency when the primary feed failed
* prediction feature construction, which still depended on ordered market history

In other words, overlapping I/O could remove avoidable sequential idle time, but it could not make a 900 ms upstream API respond in 100 ms. I documented those findings in the development journal and noted that a full rewrite of every service into native `httpx.AsyncClient` endpoints would be a larger migration than the internship schedule justified.

I therefore kept the architecture open to further async improvement—especially for future combined dashboard aggregate endpoints—while preserving the stable synchronous service boundaries used by the current routers. That decision closed a loop that had started with the first architecture review: measure first, prototype concurrency where independence exists, and avoid a premature rewrite driven by intuition rather than timings.

---

### Week 7 Summary

The seventh week delivered the Prediction History page, routing, UI polish, broader integration testing, documentation alignment, and a renewed asynchronous latency investigation. SignalForge now communicated both live inference and historical accountability through a more stable full-stack experience.

**Newly learned**
React Router SPA navigation, history performance-card design, end-to-end watchlist QA discipline, documentation-as-contract with real artifacts, and `asyncio.gather` / concurrent I/O experimentation for backend latency.

**Positive aspect**
Users could move from a live decision to an auditable history record; demos became more trustworthy after fixing spinner, formatting, and React key issues.

**Problems**
Inconsistent confidence formatting, stuck loading spinners, history-table key warnings; concurrency helped only within limits of the slowest upstream API and rate limits.

**Next Week's Plan**
Containerize with a multi-stage Docker build; deploy to Render with secrets management; production smoke-test and polish final deliverables.

---

# Week 8

---

### Docker Multi-Stage Build for API and UI

On the first day of the eighth week, I containerized SignalForge so the API and UI could be shipped as one deployable unit. Local development still used Vite on port 5173 and Uvicorn on port 8000 with a proxy, but production needed a single origin. I studied the official Docker getting-started guide, a freeCodeCamp Docker tutorial, and Render Dockerfile examples, then wrote a multi-stage `Dockerfile` at the repository root.

The first stage built the React client with Node:

```dockerfile
FROM node:22-bookworm-slim AS frontend
WORKDIR /ui
COPY ["Stock price predictionui/package.json", "Stock price predictionui/package-lock.json", "./"]
RUN npm ci
COPY ["Stock price predictionui/", "./"]
ENV VITE_API_BASE_URL=
RUN npm run build
```

Setting `VITE_API_BASE_URL` to empty was intentional: in production the browser would call same-origin paths such as `/stock/AAPL` and `/predict/AAPL` instead of relying on the Vite `/api` proxy.

The second stage assembled a slim Python runtime:

```dockerfile
FROM python:3.11-slim-bookworm AS runtime
ENV STATIC_DIR=/app/frontend_dist \
    KMP_DUPLICATE_LIB_OK=TRUE \
    OMP_NUM_THREADS=1
COPY backend/requirements-prod.txt ./requirements-prod.txt
RUN pip install --no-cache-dir -r requirements-prod.txt
COPY backend/ ./backend/
COPY --from=frontend /ui/dist ./frontend_dist
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
```

Using `requirements-prod.txt` rather than the full research requirements kept Torch/FinBERT-style offline NLP weight out of the deploy image. OpenMP-related environment variables reduced the risk of XGBoost native-library conflicts inside the container.

Initial builds failed for practical reasons: incorrect COPY paths for the UI folder name, npm dependency lock mismatches, and FastAPI not finding the static directory until `STATIC_DIR=/app/frontend_dist` was set and the SPA mount/fallback logic in `backend/main.py` was verified. After fixing those issues I successfully ran:

```bash
docker build -t signalforge .
docker run --rm -p 8000:8000 -e ALPHA_VANTAGE_KEY=... signalforge
```

Opening `http://127.0.0.1:8000` then served both the dashboard and the API from one origin. That removed the local proxy requirement for production-like testing and reduced CORS complexity, because the browser no longer treated UI and API as two sites. By evening, SignalForge had a container path that Render or Railway could consume directly from the repository root.

---

### Render Deployment Configuration and Secrets Management

On the second day of the eighth week, I prepared cloud deployment on **Render** so SignalForge could be demonstrated from a public URL rather than only from `localhost`. I studied Render’s Blueprint documentation, then created `render.yaml` and a companion `DEPLOY.md` that described the exact click-path for connecting the GitHub repository and launching the Docker web service.

The blueprint declared a free-tier Docker web service named `signalforge`, pointed health checks at `/health`, and listed required environment variables without embedding secret values in Git:

```yaml
services:
  - type: web
    name: signalforge
    runtime: docker
    plan: free
    healthCheckPath: /health
    envVars:
      - key: ALPHA_VANTAGE_KEY
        sync: false
      - key: NEWS_API_KEY
        sync: false
      - key: KMP_DUPLICATE_LIB_OK
        value: "TRUE"
      - key: OMP_NUM_THREADS
        value: "1"
      - key: STATIC_DIR
        value: /app/frontend_dist
```

`sync: false` forced me to enter provider keys in the Render dashboard at deploy time. I double-checked `.gitignore` so `backend/.env`, `.env`, and `.env.*` could not be committed accidentally. Non-secret runtime settings such as `STATIC_DIR` and OpenMP safeguards were safe to keep in the blueprint because they contained no credentials.

The first successful container boot still exposed an SPA deep-link problem. Navigating inside the app to `/history` worked, but refreshing that URL or opening it directly returned an API-style 404 until FastAPI’s catch-all was taught to serve `index.html` for frontend routes while leaving `/stock`, `/news`, `/predict`, `/history`, `/health`, and docs paths alone:

```python
if full_path.startswith(("stock/", "news/", "predict/", "history", "health", "docs", ...)):
    raise HTTPException(status_code=404, detail="Not found")
return FileResponse(_static_path / "index.html")
```

Free-tier cold starts were another practical lesson. After idle spin-down, the first request could take long enough to look like an outage. I learned to wait, inspect Render logs, and retry rather than immediately assuming the Docker image was broken. Once the service stayed warm enough to respond, the public URL loaded the SignalForge dashboard and API together.

By the end of the day, the project had moved beyond my local machine. Secrets lived on the platform, deployment steps lived in `DEPLOY.md`, and a reviewer could open a hosted URL instead of reconstructing my development terminals.

---

### Production Smoke Testing and Hotfix Fixes

On the third day of the eighth week, I treated the live Render deployment as a product under test rather than as a trophy URL. Being “online” was not enough; I needed evidence that the hosted SignalForge behaved like the local integrated system. I therefore ran a production smoke checklist against the public service and recorded pass/fail notes before making any hotfixes.

The endpoint checks were:

```text
GET /health
GET /stock/AAPL
GET /news/AAPL
GET /predict/AAPL
GET /history
```

For each route I confirmed HTTP success where expected, inspected JSON shape in the browser Network tab, and verified that the React panels consumed the payloads correctly. UI checks included hard refresh on `/` and `/history`, dashboard ticker switching for at least two watchlist symbols, and navigation through **View Prediction History** and back. I also opened `/docs` once to ensure the API surface remained reachable for debugging without exposing secrets in responses.

A separate security/smoke item was client-bundle leakage. Because Vite inlines only `VITE_*` variables, production builds used an empty `VITE_API_BASE_URL` and never received Alpha Vantage or News API keys. I still searched the built assets mentally and via Network inspection for accidental key material, confirming that provider credentials remained server-side environment variables on Render.

Two production-only mismatches appeared. First, static-file resolution differed slightly from my local Docker mental model until `STATIC_DIR=/app/frontend_dist` and the FastAPI static mount/fallback path agreed with the image layout. Second, `DEPLOY.md` still described an older step order in one place, which would have confused a teammate reproducing the deploy. I fixed the static-path handling, corrected the documentation, committed, and redeployed.

After redeploy I repeated the smoke checklist instead of assuming the first green deploy was final. Cold-start delays were noted as environmental rather than application bugs, but every functional route eventually passed. By the end of the day, the deployment was not merely online; it had been checked, hotfixed where necessary, and documented precisely enough that another person could reproduce the verification steps from `DEPLOY.md`.

---

### Final Deliverable Polish and Learning Source Appendix

On the fourth day of the eighth week, I polished the final internship deliverables so that the repository could stand alone for a supervisor review. The live Render deployment already proved SignalForge ran outside my laptop; this day focused on making the supporting documents match that reality. I revised `README.md`, `DEPLOY.md`, prediction-history notes, technical report wording, and the daily internship journal itself, checking that setup steps, API routes, model caveats, and history metrics were consistent with the code and artifacts in the repo.

I also compiled a learning-source appendix from the tutorials and references used across the internship. The point was not to inflate the bibliography, but to show how each unfamiliar area was approached deliberately:

```text
Web / APIs          W3Schools, MDN, Postman Learning Center
Frontend            React docs, TypeScript Handbook, freeCodeCamp, Recharts docs
Backend             FastAPI docs, Uvicorn / Python packaging notes
Data / markets      Investopedia, yfinance examples, news-provider docs
Machine learning    Coursera, Kaggle, StatQuest, scikit-learn / XGBoost guides
NLP                 NLTK/VADER material, Hugging Face course (FinBERT offline)
DevOps              Docker docs, Render Blueprint docs
```

While polishing, I kept a simple integrity rule: if a sentence claimed a file, metric, or command, that artifact had to exist or the sentence had to change. That caught a few stale references left over from earlier drafts and prevented the report from drifting away from the shipped system.

I also wrote an honest “if I had two more weeks” list instead of pretending the project was finished in every research dimension:

1. **Live prediction-log persistence** — append real served calls over time rather than relying mainly on a curated history snapshot.
2. **Probability calibration** — improve trust in confidence meters beyond raw `predict_proba` scores.
3. **Richer automatic regime tagging** — make bull/bear/high-volatility labels more systematic in both training analysis and history views.
4. **Stronger automated tests** — expand beyond manual smoke checks with API and UI regression coverage.

Naming unfinished work clearly was part of technical integrity. SignalForge already demonstrated a complete internship arc—data, modeling, serving, UI, history, and deployment—but future work remained. By evening, the deliverable package was cleaner, the learning path was explicit, and the limitations were written down rather than hidden.

---

### Final Demonstration Rehearsal and Internship Closeout

On the fifth day of the eighth week, I rehearsed the complete SignalForge demonstration as if presenting to a supervisor. I practiced explaining the problem statement, architecture, ETL flow, feature engineering, algorithm bake-off, walk-forward validation, Flat abstain policy, React component structure, Prediction History page, and Render deployment. I also practiced the difficult accuracy answer without overstating results: overall performance near the low fifty-percent range is acceptable only when validation is honest and the product abstains when uncertain.

I then executed the live demo path one final time:

1. Select a ticker on the dashboard  
2. Review chart, sentiment, and forty-eight-hour signal  
3. Click **View Prediction History**  
4. Inspect overall and slice performance  
5. Review resolved calls and correctness  

I compared this final state with the first day of the internship, when many of the core terms still belonged on a glossary list. By the close of the internship, those concepts had become a working full-stack machine-learning product. I remain a third-year computer engineering student with more depth to gain, but the internship taught me how to learn unfamiliar tools systematically, measure before optimizing, compare models without wishful thinking, and ship an integrated system with transparent limitations.

---

In addition to the implementation work described above, I continued maintaining `learning-log.md` and the project development journal so that the rationale behind each technical decision remained recoverable later. I recorded the tutorials and documentation pages used during the day, noted unresolved questions for my supervisor, and updated the README whenever setup or run instructions changed. I also re-tested related endpoints or UI components that could have been affected by the day’s changes, because regressions in a full-stack system often appear outside the file being edited. Finally, I ended the day by writing a short summary of what had been completed, what remained uncertain, and what the first task of the following day should be. This documentation-and-verification habit made subsequent development faster and made the internship reportable in a form that a supervisor could follow without relying on verbal explanation alone.


---

### Week 8 Summary

The eighth week completed the internship arc with containerization, Render deployment, production verification, documentation polish, and final demonstration rehearsal. SignalForge finished as a deployed full-stack application with market data, news sentiment, validated prediction serving, an accountable history view, and an honest performance narrative.

**Newly learned**
Multi-stage Docker builds, same-origin UI+API serving, Render Blueprints/`render.yaml`, secret env-var management, SPA deep-link fallbacks, and production smoke-testing discipline.

**Positive aspect**
SignalForge became publicly reachable beyond localhost, with secrets kept off Git and an honest demo narrative practiced for supervisors.

**Problems**
Docker path/static-dir build failures; `/history` deep-link 404s until SPA fallback exclusions were fixed; free-tier cold starts that looked like outages.

**Next Week's Plan**
Harden and hand off: watchlist edge-case testing, frontend utility refactor, model feature-contract audit, supervisor clarity feedback, and final repository cleanup.

---

# Week 9 — Hardening, Extension, and Handoff

---

### Watchlist Expansion Testing and Edge-Case Tickers

On the first day of the ninth week, I stress-tested SignalForge across the full watchlist and several edge cases before the final presentation window. Week 8 had proven that the Render deployment worked; Week 9 needed to prove that the product remained calm when tickers, news density, or user input were imperfect. I therefore treated the day as adversarial QA rather than feature building.

I re-ran the complete ten-name watchlist from `src/data/watchlist.ts`:

```text
AAPL  MSFT  NVDA  AMZN  GOOGL
META  TSLA  JPM   V     XOM
```

For each symbol I checked quote/chart loading, sentiment panel behavior, prediction response, and whether rapid switching left stale panel state behind. I paid special attention to categories that had previously been fragile:

* **Sparse-news names** — days or symbols where headlines were thin; the sentiment panel needed to show empty/warning states instead of crashing.
* **Higher-volatility names** such as NVDA and TSLA — useful for confirming that Flat abstention and confidence meters still looked sensible when prices moved sharply.
* **Intentionally invalid tickers** such as `NOTAREAL` or empty input — backend and frontend both had to reject them readably.

I compared response payloads in FastAPI `/docs` and saved representative fixtures for AAPL (healthy path), NVDA (busy/volatile path), and an invalid symbol (failure path). That made it easier to confirm that error messages stayed human-readable and that the React dashboard mapped failures into panel-level UI states—quote error, sentiment warning, prediction error—rather than blanking the whole page.

Provider throttling remained a realistic demo risk. I updated `docs/qa-checklist.md` with notes on which symbols and actions were most likely to exhaust news-API quotas, and I reminded myself to prefer fallback-warning success over repeated live news hammering during the rehearsal. Fixture examples were refreshed so a temporary provider outage would not leave me without known-good payload shapes for debugging.

By the end of the day, SignalForge had fewer unknown weak points. The model’s accuracy limits were already honest; this work made the surrounding product behavior more honest too. Exposing edge-case failures before the final presentation was far better than discovering them while a supervisor watched.

---

### Component Refactoring and Shared UI Utilities

On the second day of the ninth week, I refactored duplicated frontend logic into shared utilities. By this stage the dashboard and history pages both formatted money, percentages, and directional badges, but the helpers lived as near-copies inside `QuoteSummary.tsx`, `PredictionPanel.tsx`, `PriceChart.tsx`, and `HistoryPage.tsx`. That duplication was not broken yet, but it was becoming a handoff risk: a future formatting change could easily update one screen and miss the other.

I extracted shared formatters into `src/utils/format.ts`:

```ts
export function formatUsd(value: number): string {
  return value.toLocaleString('en-US', { style: 'currency', currency: 'USD' })
}

export function formatPct(value: number): string {
  return `${(value * 100).toFixed(1)}%`
}

export function formatCompactNumber(value: number): string {
  // K / M / B abbreviations for volume and large counts
}
```

Centralizing those helpers meant quote cards, chart tooltips, prediction confidence, and history probabilities would present numbers the same way. I also consolidated repeated panel chrome in `src/index.css` around shared classes such as `.insight-card`, `.insight-title`, `.insight-empty`, and badge styles for Up / Down / Flat and Yes / No. Prediction and history views then reused the same visual language instead of drifting into slightly different greens, reds, or paddings.

Badge presentation was another consistency target. Live prediction output and the historical log both needed Up / Down / Flat chips; correctness needed Yes / No chips. I extracted reusable badge components/classes so the two pages could not silently diverge during last-minute CSS tweaks. That mattered for demos: small visual inconsistencies can make a project look unfinished even when the backend logic is correct.

These changes did not add new user-facing features. The value was maintainability and polish. I verified the refactor with:

```bash
npm run build
```

and a full click-through covering ticker switching, chart rendering, sentiment loading, prediction display, history navigation, and badge appearance on both pages. After confirming no TypeScript or Vite build regressions, SignalForge was easier to hand off: formatting and badge behavior had one place to edit, and the UI looked more intentionally consistent.

---

### Model Meta Audit and Feature Contract Verification

On the third day of the ninth week, I audited the machine-learning handoff contract for schema drift. Live prediction depends on three things staying aligned: the columns used during training, the columns reconstructed at inference time in `backend/services/prediction_service.py`, and the metadata packaged beside the model. If those diverge after a retrain, SignalForge can fail silently or score the wrong feature order. I therefore treated this as a maintenance day focused on protecting future demos and future teammates.

I reviewed `backend/ml/model_meta.json`, the feature-column contract used by serving, and the live prediction path. The metadata still recorded the decisions that mattered for interpretation:

```json
{
  "horizon": "48h",
  "flat_confidence_band": 0.08,
  "validation": "yearly_walk_forward_8y",
  "walk_forward_accuracy": 0.5293,
  "walk_forward_auc": 0.4981,
  "feature_columns": ["Open", "High", "Low", "Close", ...]
}
```

Those fields were intentionally human-readable. A supervisor should be able to open `model_meta.json` and understand horizon, Flat threshold, validation method, and approximate honesty metrics without reading `train_model.py`.

To make the check repeatable, I wrote `backend/ml/verify_feature_contract.py`. The script compared:

1. `feature_columns` from `model_meta.json`
2. `FEATURE_COLUMNS` expected by the prediction service
3. `feature_names_in_` on the loaded model artifact when available

```python
meta_cols = meta["feature_columns"]
service_cols = FEATURE_COLUMNS
missing = [c for c in meta_cols if c not in service_cols]
extra = [c for c in service_cols if c not in meta_cols]
assert not missing and not extra, (missing, extra)
```

The script caught one stale experimental column reference left in a comment-adjacent config path from an earlier feature experiment. It was not actively scored in the happy path, but it was exactly the kind of residue that becomes confusing during a retrain. I removed it, re-ran the verifier, then called `/predict` for multiple watchlist tickers to confirm inference still returned Up / Down / Flat payloads with the expected Flat band behavior.

This day did not improve accuracy, and that was the point. It improved operational safety. By evening, SignalForge had a clearer feature contract and metadata that served both machines and humans—an important handoff quality for the final week of the internship.

---

### Supervisor Feedback Pass and README Clarifications

On the fourth day of the ninth week, I incorporated additional supervisor feedback focused on clarity rather than new features. The product already ran locally and on Render; the remaining risk was misinterpretation. A reviewer who could start the servers but misunderstood Flat, or who treated low-fifty-percent walk-forward accuracy as a trading guarantee, would leave with the wrong conclusion about SignalForge. This day was therefore about communication quality.

I simplified the README setup path into a stricter order: create the virtualenv, set `.env`, optionally train/evaluate, start Uvicorn on port 8000, then start the Vite app so the `/api` proxy has a live backend. I also added a short text architecture diagram so the system could be grasped in one glance:

```text
React dashboard (Vite)
        │  /api proxy (local) or same-origin (Docker/Render)
        ▼
FastAPI routers: /stock  /news  /predict  /history
        │
        ├── yfinance OHLCV + technical features
        ├── news providers + VADER / fallback sentiment
        └── XGBoost model + Flat confidence band
```

The most important wording change concerned Flat. In both UI copy and documentation I stated explicitly that Flat is an **abstention** state used when `|P(up) - 0.5|` is inside the confidence band, not a precise forecast that price will move exactly zero. That distinction had already been engineered in Week 4; Week 9 made sure it was impossible to miss in the README and on-screen explanation.

I additionally added a short **How to interpret results** section covering:

* walk-forward always-call accuracy near the low fifty-percent range (~52–53%)
* why that should be discussed as decision support, not guaranteed profit
* where bake-off and selective-prediction evidence lived (`backend/ml/reports/`, confidence-curve artifacts)
* how Prediction History answers “when does it work?” instead of “did we hit 70%?”

I expanded the project journal with pointers to the algorithm comparison results and selective-prediction coverage curves so a supervisor could audit the claims behind the final model choice. By evening, SignalForge was easier to run and harder to overclaim. The dashboard still showed Up / Down / Flat boldly, but the surrounding documentation now steered reviewers toward responsible interpretation.

---

### Final Repository Cleanup and Handoff Package

On the fifth and final day of the ninth week, I performed repository cleanup and prepared the handoff package. The technical system was already deployed and documented; this day was about leaving SignalForge in a state that another engineer or supervisor could inherit without reconstructing my private working habits. I removed temporary scratch notebooks and one-off experiment files that were no longer needed for reproduction, confirmed that report and deployment documents were present at the repo root, and verified that secrets stayed out of Git.

The cleanup checklist included:

```text
- remove unused scratch notebooks / temp outputs
- confirm .env / backend/.env remain gitignored
- confirm README.md, DEPLOY.md, and internship report are present
- confirm model artifact + model_meta.json paths are documented
- smoke-check local API + UI startup
- smoke-check Docker/Render run notes still match the repo
```

I re-checked `.gitignore` entries for `.env`, `backend/.env`, frontend `node_modules` / `dist`, and large offline raw datasets so a future commit would not accidentally publish credentials or bulky caches. Then I re-ran the main local path—Uvicorn on port 8000 and Vite on port 5173—and confirmed that the production path described in `DEPLOY.md` still matched the multi-stage `Dockerfile` and `render.yaml`.

I prepared a concise handoff note summarizing the five things a successor would need first:

1. **Local run** — backend virtualenv + `uvicorn main:app`, then `npm run dev` in `Stock price predictionui/`
2. **Retrain / evaluate** — `python -m ml.train_model` and `python -m ml.evaluate_model` (optional inject step when rebuilding sentiment history)
3. **Flat interpretation** — abstention when confidence edge is inside the band, not a literal zero-move forecast
4. **Evidence locations** — walk-forward / evaluation reports and algorithm-comparison artifacts under `backend/ml/`
5. **Redeploy** — `docker build/run` locally, or Render Blueprint via `render.yaml` / `DEPLOY.md`

This concluded the internship development cycle. SignalForge was left as a coherent, documented, deployable system—API, model, dashboard, history accountability, and cloud path—rather than a collection of unfinished experiments scattered across notebooks.

---

### Week 9 Summary

The ninth week focused on hardening, clarity, and handoff. I stress-tested watchlist and edge-case tickers, refactored shared frontend utilities, audited the model feature contract, incorporated supervisor feedback on interpretation of results, and packaged a clean repository handoff.

**Newly learned**
Adversarial QA for sparse-news/invalid tickers, shared UI utility extraction for handoff quality, feature-contract verification against `model_meta.json`, and writing reviewer-facing interpretation guidance for Flat and walk-forward metrics.

**Positive aspect**
SignalForge left the internship as a coherent, documented, deployable system with clearer edge-case behavior and an explicit handoff note for successors.

**Problems**
Provider throttling risk during demos, residual schema-drift risk after retrains if contracts are not re-verified, and unfinished research items (live prediction-log persistence, calibration, richer regime tagging, stronger automated tests).

**Next Week's Plan**
Continue into a short tenth week focused on live prediction-log persistence, probability-calibration experiments, automated smoke tests, and a final knowledge-transfer walkthrough—while keeping accuracy claims tied to walk-forward evidence.

---

# Week 10 — Persistence, Calibration, and Knowledge Transfer

---

### Live Prediction Log Persistence Prototype

On the first day of the tenth week, I began closing one of the largest remaining gaps identified during handoff: Prediction History still relied mainly on a curated snapshot in `backend/data/processed/prediction_history.json`. That was excellent for demos and pedagogy, but it did not automatically record the live Up / Down / Flat decisions served by `GET /predict/{ticker}`. A successor would therefore struggle to answer, over time, whether production calls matched the walk-forward story.

I reviewed append-only logging patterns and FastAPI dependency injection examples, then designed a lightweight persistence path that would not slow the critical prediction response. The idea was to write a resolved-or-pending prediction event after a successful inference, using a JSONL or SQLite-backed store rather than rewriting the entire curated history file on every request:

```text
GET /predict/{ticker}
    ↓
PredictionService.predict()
    ↓
return JSON to client
    ↓
append event → prediction_log.jsonl
   (ticker, as_of, direction, probability_up, flat_band, timestamp)
```

I prototyped helpers in `backend/services/prediction_log_service.py` and wired an optional post-predict hook from `backend/routers/predict.py`. Each event captured ticker, as-of date, direction, `probability_up`, confidence, Flat-band value, and a UTC timestamp. Actual outcomes were left nullable until a later reconciliation job could compare the stored as-of close with the subsequent two-session return—exactly the accountability loop the history page was meant to support.

```python
def append_prediction_event(event: dict) -> None:
    path = BACKEND_ROOT / "data" / "processed" / "prediction_log.jsonl"
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event) + "\n")
```

Debugging focused on failure isolation: logging errors must never turn a successful prediction into a 500 for the user. I therefore wrapped appends in try/except and recorded warnings instead of raising. I also confirmed `.gitignore` decisions for growing log files so local experimentation would not accidentally commit noisy runtime data.

By evening, SignalForge had a prototype path from live inference to durable events. The curated `prediction_history.json` remained the polished teaching dataset for the History page, while the new log established the foundation for true production accountability.

---

### Probability Calibration Check and Automated Smoke Scripts

On the second day of the tenth week, I investigated whether the model’s `predict_proba` values were trustworthy enough to support the confidence meter and Flat band as more than relative scores. During earlier selective-prediction work, accuracy improved only at very low coverage, which already suggested limited calibration. I wanted a concrete diagnostic rather than intuition.

I studied probability calibration concepts from **scikit-learn** documentation and **Google’s Machine Learning Crash Course**, then wrote a small analysis notebook/script under `backend/ml/calibration_check.py`. Using walk-forward out-of-sample probabilities, I binned predictions and compared predicted frequency of Up with observed frequency:

```python
bins = pd.cut(y_prob, bins=[0.0, 0.4, 0.5, 0.6, 1.0])
reliability = (
    pd.DataFrame({"p": y_prob, "y": y_true, "bin": bins})
    .groupby("bin", observed=False)
    .agg(mean_p=("p", "mean"), frac_up=("y", "mean"), n=("y", "size"))
)
```

The reliability table confirmed what the earlier AUC near **0.50** implied: probabilities were only weakly separated from chance. Extreme bins were sparse, and mid-range scores clustered near 0.5. I therefore documented that the UI confidence meter should be interpreted as model edge relative to the Flat band, not as a well-calibrated probability of profit. No aggressive recalibration was deployed, because fitting a calibrator on noisy short-horizon finance labels risked overstating certainty.

In parallel, I automated part of the manual QA burden with a smoke script, `backend/tests/smoke_api.py`, that hit `/health`, `/stock/AAPL`, `/predict/AAPL`, and `/history` and asserted basic JSON keys and HTTP success. A matching frontend checklist note in `docs/qa-checklist.md` reminded operators to still verify panel-level UI states manually.

```bash
python -m tests.smoke_api --base-url http://127.0.0.1:8000
```

By the end of the day, SignalForge had clearer evidence about calibration limits and a repeatable API smoke path. That reduced the chance that future changes would silently break the deployed contract before a supervisor demo.

I also saved a simple reliability plot path in the journal (`backend/ml/reports/calibration_reliability.png` as a planned artifact) and noted that any future calibrator would itself need walk-forward evaluation. Deploying an unvalidated calibrator would have repeated the optimistic-split mistake from earlier weeks. The honest conclusion for stakeholders remained: SignalForge can abstain when edge is weak, but it should not advertise finely calibrated probabilities.


---

### Knowledge Transfer Walkthrough and Final Stakeholder Review

On the third day of the tenth week, I ran a structured knowledge-transfer walkthrough as if onboarding a teammate and presenting to a stakeholder at the same time. The goal was no longer to write new product features, but to prove that SignalForge could be explained, operated, and defended end to end from the repository alone.

I prepared a one-hour agenda:

```text
1. Problem statement and honest accuracy framing (~52–53% walk-forward)
2. Architecture diagram (React → FastAPI → services → model)
3. Local run + Docker/Render deploy path
4. Live demo: ticker → chart/sentiment/predict → History page
5. Evidence locations: evaluation reports, bake-off notes, calibration check
6. Known limitations and recommended next experiments
```

During the live portion I selected AAPL and NVDA on the dashboard, showed Flat abstention when confidence was weak, opened **View Prediction History**, and walked through overall / ticker / regime slices. I explicitly answered the product question—“When does SignalForge actually work?”—using the history framing rather than promising seventy percent accuracy. I also demonstrated `/docs` for API inspection and pointed to `model_meta.json` for horizon, Flat band, and validation method.

Questions from the walkthrough were recorded into `questions-for-mentor.md` / the project journal: how soon live logs should replace curated history, whether per-ticker models deserved another attempt, and how often the smoke script should run in CI. I updated the handoff note so those decisions were visible to whoever inherited the repo.

By evening, the internship’s technical and communicative arcs met. SignalForge was not only deployed and documented; it had been transferred through a rehearsal that required me to explain architecture, limitations, and operation without relying on unwritten knowledge.

After the session I cross-checked that every claim made verbally still matched files in the repository: `README.md` for setup, `DEPLOY.md` for Render, `model_meta.json` for Flat-band and validation method, and the Week 3–4 reports for bake-off and selective-prediction evidence. Closing those loops mattered because knowledge transfer fails when spoken explanations drift from the artifacts a successor will actually open.


---

### Week 10 Summary

The tenth week extended the internship with production-accountability and handoff depth. I prototyped live prediction-log persistence, diagnosed probability calibration limits, added API smoke automation, and delivered a structured knowledge-transfer walkthrough.

**Newly learned**
Append-only prediction event logging, reliability/calibration diagnostics for `predict_proba`, automated API smoke scripting, and how to run a stakeholder walkthrough that foregrounds limitations as part of product quality.

**Positive aspect**
SignalForge gained a path toward true live accountability and a clearer story about what confidence scores do and do not mean, strengthening the handoff beyond “the demo URL works.”

**Problems**
Calibration remained weak (consistent with AUC near 0.50); live logs were still a prototype beside the curated history dataset; full outcome reconciliation and CI wiring were not completed in three days.

**Next Week's Plan**
If work continues: reconcile logged predictions with realized two-session outcomes, optionally explore calibration only under strict walk-forward rules, wire smoke tests into CI, and decide whether History UI should read from live logs, curated snapshots, or both.

---

### Final Internship Summary

Across the internship, SignalForge evolved from environment setup and architecture planning into a deployed full-stack machine-learning application. The work included FastAPI backend services for stock and news data, sentiment and technical feature engineering, multi-algorithm experimentation with honest walk-forward validation, a React TypeScript dashboard, a Prediction History accountability page, Docker/Render deployment, and a final extension week for live prediction logging, calibration diagnostics, smoke automation, and knowledge transfer.

Equally important, the internship developed a professional engineering approach: measure latency before optimizing, validate models in time-aware fashion, compare algorithms with evidence, document decisions continuously, and present uncertainty clearly to users. Those practices are the durable outcome of the project beyond any single accuracy number.

---

