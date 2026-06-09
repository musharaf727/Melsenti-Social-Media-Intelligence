from pydantic import BaseModel


class PredictionResult(BaseModel):

    label: str

    score: float