from fastapi import FastAPI
from backend.api.routes import router
from backend.database.db import Base, engine
from backend.core.logger import logger

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Melsenti",
    version="1.0.0"
)

app.include_router(router)


@app.on_event("startup")
def startup_event():
    logger.info("Melsenti API started successfully")


@app.on_event("shutdown")
def shutdown_event():
    logger.info("Melsenti API shutting down")