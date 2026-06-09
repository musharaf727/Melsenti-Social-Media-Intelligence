from backend.database.db import SessionLocal
from backend.database.models import Analysis


def save_analysis(data: dict):

    db = SessionLocal()

    record = Analysis(

        text=data["text"],

        sentiment=data["sentiment"]["label"],

        sentiment_score=data["sentiment"]["score"],

        emotion=data["emotion"]["label"],

        emotion_score=data["emotion"]["score"],

        topics=",".join(data["topics"]),

        keywords=",".join(data["keywords"])
    )

    db.add(record)

    db.commit()

    db.close()


def get_all_analyses():

    db = SessionLocal()

    records = db.query(Analysis).all()

    db.close()

    return records