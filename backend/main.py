from fastapi import FastAPI
from backend.api.routes import router

app = FastAPI(
    title="Melsenti"
)

app.include_router(router)