from fastapi import FastAPI

from backend.api.routes import router

from backend.core.config import settings


app = FastAPI(

    title=settings.PROJECT_NAME,

    version=settings.VERSION
)

app.include_router(router)