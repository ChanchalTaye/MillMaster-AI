from pydantic import BaseModel


class PolPredictRequest(BaseModel):
    fiber: float
    moisture: float
    variety: str


class FailurePredictRequest(BaseModel):
    temperature: float
    vibration: float
    runtime_hours: float


class PredictionResponse(BaseModel):
    prediction: float
    probability: float
    confidence: str
    model_version: str
    input_received: dict
