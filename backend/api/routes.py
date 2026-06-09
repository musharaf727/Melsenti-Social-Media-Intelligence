from fastapi import APIRouter, HTTPException

from backend.schemas.request_schema import TextRequest

from backend.services.sentiment_service import analyze_sentiment
from backend.services.emotion_service import analyze_emotion
from backend.services.topic_service import detect_topics
from backend.services.keyword_service import extract_keywords
from backend.services.analytics_service import get_dashboard_stats

from backend.database.crud import save_analysis

router = APIRouter()


@router.get("/")
def home():

    return {"project": "Melsenti", "status": "running"}


@router.post("/analyze")
def analyze(request: TextRequest):

    try:

        sentiment = analyze_sentiment(request.text)

        emotion = analyze_emotion(request.text)

        topics = detect_topics(request.text)

        keywords = extract_keywords(request.text)

        result = {

            "text": request.text,

            "sentiment": sentiment,

            "emotion": emotion,

            "topics": topics,

            "keywords": keywords
        }

        # SAVE TO DATABASE
        save_analysis(result)

        return result

    except Exception as e:

        raise HTTPException(status_code=500, detail=str(e))
@router.get("/analytics")
def analytics():

    return get_dashboard_stats()
@router.get("/ready")
def readiness():

    return {
        "status": "ready",
        "model_loaded": True
    }