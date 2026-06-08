from dotenv import load_dotenv
import os

load_dotenv()


class Settings:

    PROJECT_NAME = os.getenv(
        "PROJECT_NAME",
        "Melsenti"
    )

    VERSION = os.getenv(
        "VERSION",
        "1.0.0"
    )

    DEBUG = os.getenv(
        "DEBUG",
        "True"
    )


settings = Settings()