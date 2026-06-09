from backend.database.crud import get_all_analyses
from collections import Counter


def get_dashboard_stats():

    data = get_all_analyses()

    sentiments = [d.sentiment for d in data]

    emotions = [d.emotion for d in data]

    topics = []

    for d in data:

        if d.topics:

            topics.extend(d.topics.split(","))

    return {

        "total_posts": len(data),

        "sentiment_distribution": dict(Counter(sentiments)),

        "emotion_distribution": dict(Counter(emotions)),

        "top_topics": dict(Counter(topics).most_common(5))
    }