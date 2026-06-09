from transformers import pipeline
from functools import lru_cache
from backend.core.logger import logger


@lru_cache(maxsize=1)
def get_emotion_model():

    logger.info("Loading emotion model...")

    return pipeline(
        "text-classification",
        model="j-hartmann/emotion-english-distilroberta-base"
    )


def analyze_emotion(text: str):

    model = get_emotion_model()

    result = model(text)

    # 🔥 SAFE NORMALIZATION (fixes ALL transformer format issues)
    if isinstance(result, list):

        # Case 1: [[{...}]]
        if len(result) > 0 and isinstance(result[0], list):
            prediction = result[0][0]

        # Case 2: [{...}]
        else:
            prediction = result[0]

    else:
        raise ValueError("Unexpected model output format")

    return {
        "label": prediction["label"],
        "score": round(float(prediction["score"]), 4)
    }