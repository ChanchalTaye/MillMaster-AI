from fastapi import APIRouter

from app.schemas.predict import PolPredictRequest, FailurePredictRequest, PredictionResponse
from app.ml.pol_predictor import PolPredictor
from app.ml.failure_predictor import FailurePredictor

router = APIRouter()

pol_model = PolPredictor()
failure_model = FailurePredictor()


@router.post("/pol", response_model=PredictionResponse)
async def predict_pol(payload: PolPredictRequest):
    """
    Predict cane POL (sucrose %) using fiber, moisture, and variety.
    Currently uses a rule-based dummy model.
    Swap `PolPredictor` with a real trained model when ready.
    """
    result = pol_model.predict(
        fiber=payload.fiber,
        moisture=payload.moisture,
        variety=payload.variety,
    )
    return PredictionResponse(
        prediction=result["predicted_pol"],
        probability=result["probability"],
        confidence=result["confidence"],
        model_version=pol_model.version,
        input_received=payload.model_dump(),
    )


@router.post("/failure", response_model=PredictionResponse)
async def predict_failure(payload: FailurePredictRequest):
    """
    Predict machine failure probability from telemetry readings.
    Returns risk score and confidence level.
    """
    result = failure_model.predict(
        temperature=payload.temperature,
        vibration=payload.vibration,
        runtime_hours=payload.runtime_hours,
    )
    return PredictionResponse(
        prediction=result["failure_probability"],
        probability=result["failure_probability"],
        confidence=result["confidence"],
        model_version=failure_model.version,
        input_received=payload.model_dump(),
    )
