import os
import requests
import pandas as pd
from dotenv import load_dotenv

from services.sentiment_service import SentimentService


class NewsService:

    def __init__(self):

        load_dotenv()

        self.API_KEY = os.getenv("NEWS_API_KEY")
        self.BASE_URL = "https://newsapi.org/v2/everything"

        self.session = requests.Session()
        self.sentiment = SentimentService()


    def get_news(
        self,
        company: str,
        start_date: str,
        end_date: str
    ):


        all_articles = []

        page = 1


        # =================================
        # Fetch historical articles
        # =================================

        while True:

            params = {

                "q": company,
                "language": "en",
                "sortBy": "publishedAt",

                "from": start_date,
                "to": end_date,

                "pageSize": 100,
                "page": page,

                "apiKey": self.API_KEY
            }


            try:

                response = self.session.get(
                    self.BASE_URL,
                    params=params,
                    timeout=10
                )

                response.raise_for_status()

                data = response.json()


            except (requests.RequestException, ValueError) as e:

                return {
                    "error": "Failed to fetch news from NewsAPI"
                }



            if data.get("status") != "ok":

                return {
                    "error": data.get(
                        "message",
                        "Unknown error"
                    )
                }



            articles = data.get(
                "articles",
                []
            )


            if not articles:
                break


            all_articles.extend(
                articles
            )


            # Stop if less than one full page
            if len(articles) < 100:
                break


            page += 1



        if not all_articles:

            return []



        # =================================
        # Prepare sentiment analysis
        # =================================

        news = []

        texts = []


        for article in all_articles:


            title = article.get(
                "title"
            ) or ""


            description = article.get(
                "description"
            ) or ""


            text = (
                title +
                " " +
                description
            ).strip()



            texts.append(text)



            vader_score = (
                self.sentiment
                .vader_analyze(text)
            )


            news.append({

                "title": title,

                "description": description,

                "publishedAt":
                    article.get(
                        "publishedAt"
                    ),

                "sentiment_vader":
                    vader_score

            })



        # =================================
        # Batch FinBERT
        # =================================

        finbert_scores = (
            self.sentiment
            .finbert_analyze_batch(
                texts
            )
        )


        for article, score in zip(
            news,
            finbert_scores
        ):

            article[
                "finBert_score"
            ] = score



        # =================================
        # Convert dataframe
        # =================================

        df = pd.DataFrame(
            news
        )


        df["date"] = (
            pd.to_datetime(
                df["publishedAt"]
            )
            .dt.date
        )



        # =================================
        # Create sentiment labels
        # =================================

        df["positive"] = (
            df["finBert_score"]
            > 0
        )


        df["negative"] = (
            df["finBert_score"]
            < 0
        )



        # =================================
        # Daily sentiment features
        # =================================

        daily_summary = (

            df.groupby("date")

            .agg(

                avg_sentiment_vader = (
                    "sentiment_vader",
                    "mean"
                ),


                avg_sentiment_FinBert = (
                    "finBert_score",
                    "mean"
                ),


                sentiment_std = (
                    "finBert_score",
                    "std"
                ),


                positive_ratio = (
                    "positive",
                    "mean"
                ),


                negative_ratio = (
                    "negative",
                    "mean"
                ),


                article_count = (
                    "title",
                    "count"
                )

            )

            .reset_index()

        )


        # If only one article exists in a day
        daily_summary[
            "sentiment_std"
        ] = daily_summary[
            "sentiment_std"
        ].fillna(0)



        daily_summary[
            "ticker"
        ] = company.upper()



        print(daily_summary.head())


        return daily_summary.to_dict(
            orient="records"
        )