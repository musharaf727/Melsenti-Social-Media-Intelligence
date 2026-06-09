from transformers import pipeline
from functools import lru_cache
from backend.core.logger import logger


@lru_cache(maxsize=1)
def get_sentiment_model():

    logger.info("Loading sentiment model...")

    return pipeline("sentiment-analysis")


def analyze_sentiment(text: str):

    model = get_sentiment_model()

    result = model(text)

    prediction = result[0]

    return {
        "label": prediction["label"],
        "score": round(float(prediction["score"]), 4)
    }