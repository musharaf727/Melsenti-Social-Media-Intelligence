TOPICS = {

    "Battery": [
        "battery",
        "charging",
        "charger",
        "power"
    ],

    "Camera": [
        "camera",
        "photo",
        "picture",
        "video"
    ],

    "Display": [
        "screen",
        "display",
        "brightness"
    ],

    "Performance": [
        "performance",
        "speed",
        "processor",
        "lag"
    ],

    "Software": [
        "software",
        "update",
        "android",
        "ios"
    ],

    "Price": [
        "price",
        "cost",
        "expensive",
        "cheap"
    ]
}


def detect_topics(text: str):

    text = text.lower()

    detected_topics = []

    for topic, keywords in TOPICS.items():

        for keyword in keywords:

            if keyword in text:

                detected_topics.append(
                    topic
                )

                break

    if not detected_topics:

        detected_topics.append(
            "General"
        )

    return detected_topics