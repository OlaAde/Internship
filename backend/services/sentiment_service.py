"""
Production-ready sentiment scoring.

VADER is always available. FinBERT loads only when requested and when
transformers/torch are installed (optional for slim deploys).
"""

from __future__ import annotations

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


class SentimentService:
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
        self._finbert = None
        self._finbert_failed = False

    def vader_analyze(self, text: str) -> float:
        if not text:
            return 0.0
        return self.vader.polarity_scores(text)["compound"]

    @property
    def finbert(self):
        if self._finbert_failed:
            return None
        if self._finbert is None:
            try:
                from transformers import pipeline

                self._finbert = pipeline(
                    "sentiment-analysis",
                    model="ProsusAI/finbert",
                )
            except Exception:
                self._finbert_failed = True
                return None
        return self._finbert

    def finbert_analyze_batch(self, texts: list[str]) -> list[float]:
        if not texts:
            return []

        model = self.finbert
        if model is None:
            # Slim deploy / missing torch: fall back to VADER.
            return [self.vader_analyze(text) for text in texts]

        results = model(texts)
        scores = []
        for result in results:
            label = result["label"].lower()
            score = result["score"]
            if label == "positive":
                scores.append(score)
            elif label == "negative":
                scores.append(-score)
            else:
                scores.append(0.0)
        return scores
