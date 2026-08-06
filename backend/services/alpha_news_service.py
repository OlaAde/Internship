from datetime import date, timedelta
import os

import pandas as pd
import requests
from dotenv import load_dotenv

from services.sentiment_service import SentimentService


class AlphaNewsService:

    def __init__(self):
        load_dotenv()
        self.API_KEY = os.getenv("ALPHA_VANTAGE_KEY")
        self.BASE_URL = "https://www.alphavantage.co/query"
        self.session = requests.Session()
        self._sentiment = None

    @property
    def sentiment(self):
        if self._sentiment is None:
            self._sentiment = SentimentService()
        return self._sentiment

    def _fetch_feed(
        self,
        ticker: str,
        *,
        limit: int = 50,
        time_from: str | None = None,
        time_to: str | None = None,
    ):
        params = {
            "function": "NEWS_SENTIMENT",
            "tickers": ticker,
            "limit": limit,
            "sort": "LATEST",
            "apikey": self.API_KEY,
        }
        if time_from:
            params["time_from"] = time_from
        if time_to:
            params["time_to"] = time_to

        try:
            response = self.session.get(
                self.BASE_URL,
                params=params,
                timeout=15,
            )
            response.raise_for_status()
            data = response.json()
        except Exception as e:
            return {"error": str(e)}

        if isinstance(data, dict) and data.get("Note"):
            return {"error": data["Note"]}
        if isinstance(data, dict) and data.get("Information"):
            return {"error": data["Information"]}

        return data.get("feed", [])

    def _article_score(self, article: dict, ticker: str) -> float:
        score = float(article.get("overall_sentiment_score") or 0)
        ticker_upper = ticker.upper()
        for item in article.get("ticker_sentiment") or []:
            if str(item.get("ticker", "")).upper() == ticker_upper:
                try:
                    score = float(item.get("ticker_sentiment_score") or score)
                except (TypeError, ValueError):
                    pass
                break
        return score

    def get_news(self, ticker: str):
        """Historical daily sentiment used by the offline ML pipeline."""
        feed = self._fetch_feed(
            ticker,
            limit=1000,
            time_from="20110101T0000",
            time_to="20260721T2359",
        )
        if isinstance(feed, dict) and "error" in feed:
            return feed

        articles = feed or []
        if not articles:
            return []

        news = []
        texts = []
        for article in articles:
            title = article.get("title", "")
            summary = article.get("summary", "")
            text = f"{title} {summary}".strip()
            texts.append(text)
            news.append(
                {
                    "title": title,
                    "publishedAt": article.get("time_published"),
                    "sentiment_vader": self.sentiment.vader_analyze(text),
                }
            )

        finbert_scores = self.sentiment.finbert_analyze_batch(texts)
        for item, score in zip(news, finbert_scores):
            item["finBert_score"] = score

        df = pd.DataFrame(news)
        df["date"] = pd.to_datetime(
            df["publishedAt"],
            format="%Y%m%dT%H%M%S",
            errors="coerce",
        ).dt.date
        df = df.dropna(subset=["date"])
        if df.empty:
            return []

        df["positive"] = df["finBert_score"] > 0
        df["negative"] = df["finBert_score"] < 0

        daily = (
            df.groupby("date")
            .agg(
                avg_sentiment_vader=("sentiment_vader", "mean"),
                avg_sentiment_FinBert=("finBert_score", "mean"),
                sentiment_std=("finBert_score", "std"),
                positive_ratio=("positive", "mean"),
                negative_ratio=("negative", "mean"),
                article_count=("title", "count"),
            )
            .reset_index()
        )
        daily["sentiment_std"] = daily["sentiment_std"].fillna(0)
        daily["ticker"] = ticker.upper()
        return daily.to_dict(orient="records")

    def get_sentiment_bundle(
        self,
        ticker: str,
        days: int = 7,
        headline_limit: int = 10,
        feed_limit: int = 50,
    ):
        """
        Live API payload: aggregate Bullish/Bearish/Neutral label,
        latest headlines, and daily sentiment features for ML merge.
        """
        end = pd.Timestamp.utcnow()
        start = end - pd.Timedelta(days=days)
        feed = self._fetch_feed(
            ticker,
            limit=feed_limit,
            time_from=start.strftime("%Y%m%dT%H%M"),
            time_to=end.strftime("%Y%m%dT%H%M"),
        )
        if isinstance(feed, dict) and "error" in feed:
            return feed

        articles = feed or []
        ticker_upper = ticker.upper()
        rows = []
        headlines = []

        for article in articles:
            published = article.get("time_published")
            if not published:
                continue

            score = self._article_score(article, ticker_upper)
            parsed = pd.to_datetime(
                published,
                format="%Y%m%dT%H%M%S",
                errors="coerce",
            )
            if pd.isna(parsed):
                continue

            title = (article.get("title") or "").strip()
            rows.append(
                {
                    "date": parsed.date(),
                    "score": score,
                    "title": title,
                }
            )
            headlines.append(
                {
                    "title": title,
                    "url": article.get("url") or "",
                    "source": (article.get("source") or {}).get("name")
                    if isinstance(article.get("source"), dict)
                    else (article.get("source") or ""),
                    "publishedAt": parsed.strftime("%Y-%m-%d %H:%M"),
                    "score": round(score, 4),
                }
            )

        headlines = headlines[:headline_limit]

        if not rows:
            return {
                "label": "Neutral",
                "aggregate_score": 0.0,
                "headlines": [],
                "days": [],
            }

        df = pd.DataFrame(rows)
        aggregate_score = float(df["score"].mean())
        if aggregate_score > 0.05:
            label = "Bullish"
        elif aggregate_score < -0.05:
            label = "Bearish"
        else:
            label = "Neutral"

        df["positive"] = df["score"] > 0.05
        df["negative"] = df["score"] < -0.05
        daily = (
            df.groupby("date")
            .agg(
                avg_sentiment_vader=("score", "mean"),
                avg_sentiment_FinBert=("score", "mean"),
                sentiment_std=("score", "std"),
                positive_ratio=("positive", "mean"),
                negative_ratio=("negative", "mean"),
                article_count=("title", "count"),
            )
            .reset_index()
        )
        daily["sentiment_std"] = daily["sentiment_std"].fillna(0)
        daily["ticker"] = ticker_upper
        days_payload = daily.to_dict(orient="records")
        for row in days_payload:
            row["date"] = str(row["date"])

        return {
            "label": label,
            "aggregate_score": round(aggregate_score, 4),
            "headlines": headlines,
            "days": days_payload,
        }

    def get_recent_daily_sentiment(
        self,
        ticker: str,
        days: int = 7,
        limit: int = 50,
    ):
        bundle = self.get_sentiment_bundle(
            ticker,
            days=days,
            headline_limit=10,
            feed_limit=limit,
        )
        if isinstance(bundle, dict) and "error" in bundle:
            return bundle
        return bundle.get("days", [])

    def load_recent_daily_frame(
        self,
        ticker: str = "AAPL",
        months: int = 10,
        limit: int = 1000,
    ) -> pd.DataFrame:
        """
        Fetch recent Alpha Vantage news in monthly windows and return the
        ML daily-sentiment schema. Chunking improves coverage on free-tier
        keys that otherwise only return the latest few weeks.
        """
        end = pd.Timestamp.utcnow().tz_localize(None)
        start = end - pd.DateOffset(months=months)

        article_rows = []
        cursor = start
        while cursor < end:
            window_end = min(cursor + pd.DateOffset(months=1), end)
            feed = self._fetch_feed(
                ticker,
                limit=min(limit, 1000),
                time_from=cursor.strftime("%Y%m%dT0000"),
                time_to=window_end.strftime("%Y%m%dT2359"),
            )
            if isinstance(feed, dict) and "error" in feed:
                # If a window fails (rate limit), keep what we have so far
                if article_rows:
                    print(f"Alpha window stopped early: {feed['error']}")
                    break
                raise RuntimeError(feed["error"])

            for article in feed or []:
                published = article.get("time_published")
                if not published:
                    continue
                parsed = pd.to_datetime(
                    published,
                    format="%Y%m%dT%H%M%S",
                    errors="coerce",
                )
                if pd.isna(parsed):
                    continue
                article_rows.append(
                    {
                        "date": parsed.normalize(),
                        "score": self._article_score(article, ticker),
                        "title": (article.get("title") or "").strip(),
                    }
                )
            # Free-tier: ~1 request/second
            import time
            time.sleep(1.05)
            cursor = window_end

        if not article_rows:
            return pd.DataFrame(
                columns=[
                    "date",
                    "avg_sentiment_vader",
                    "avg_sentiment_FinBert",
                    "sentiment_std",
                    "positive_ratio",
                    "negative_ratio",
                    "article_count",
                ]
            )

        df = pd.DataFrame(article_rows).drop_duplicates(
            subset=["date", "title"]
        )
        df["positive"] = df["score"] > 0.05
        df["negative"] = df["score"] < -0.05
        daily = (
            df.groupby("date", as_index=False)
            .agg(
                avg_sentiment_vader=("score", "mean"),
                avg_sentiment_FinBert=("score", "mean"),
                sentiment_std=("score", "std"),
                positive_ratio=("positive", "mean"),
                negative_ratio=("negative", "mean"),
                article_count=("title", "count"),
            )
        )
        daily["sentiment_std"] = daily["sentiment_std"].fillna(0.0)
        return daily.sort_values("date").reset_index(drop=True)
