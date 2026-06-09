import yake


kw_extractor = yake.KeywordExtractor(
    lan="en",
    n=2,
    top=5
)


def extract_keywords(text: str):

    keywords = kw_extractor.extract_keywords(
        text
    )

    return [

        keyword

        for keyword, score

        in keywords
    ]