from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

logger.info("Loading sentiment model...")

sentiment_pipeline = pipeline(
    task="text-classification",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)

logger.info("Model loaded.")

def predict_sentiment(text: str):

    result = sentiment_pipeline(text)

    return result[0]