from sqlalchemy import Column, Integer, String, Float
from backend.database.db import Base


class Analysis(Base):

    __tablename__ = "analysis"

    id = Column(Integer, primary_key=True, index=True)

    text = Column(String)

    sentiment = Column(String)

    sentiment_score = Column(Float)

    emotion = Column(String)

    emotion_score = Column(Float)

    topics = Column(String)

    keywords = Column(String)