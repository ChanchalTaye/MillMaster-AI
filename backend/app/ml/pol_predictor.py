"""
POL Predictor — Pluggable ML Model

Currently uses a rule-based formula as a dummy model.
To plug in a real model:
1. Replace the __init__ body with model loading (e.g., joblib.load)
2. Replace the predict() body with model.predict()

Interface contract:
    predict(fiber, moisture, variety) -> dict with keys:
        - predicted_pol: float
        - probability: float (0–1)
        - confidence: str (LOW | MEDIUM | HIGH)
"""

from app.ml.base import BasePredictor

# Variety correction factors (dummy calibration)
VARIETY_COEFFICIENTS = {
    "CO-86032": 1.02,
    "CO-99004": 1.00,
    "CO-0238": 0.98,
    "CoC-671": 0.96,
    "default": 1.00,
}


class PolPredictor(BasePredictor):
    version = "pol-dummy-v1.0"

    def predict(self, fiber: float, moisture: float, variety: str) -> dict:
        # Simplified agronomic formula
        coeff = VARIETY_COEFFICIENTS.get(variety, VARIETY_COEFFICIENTS["default"])
        raw_pol = (14.5 - (moisture * 0.06) + (fiber * 0.04)) * coeff
        predicted_pol = round(max(8.0, min(18.0, raw_pol)), 2)

        # Probability: 1 = very confident when inputs are in normal range
        in_range = (10 <= moisture <= 80) and (5 <= fiber <= 20)
        probability = round(0.88 if in_range else 0.62, 2)
        confidence = "HIGH" if probability >= 0.85 else "MEDIUM" if probability >= 0.7 else "LOW"

        return {
            "predicted_pol": predicted_pol,
            "probability": probability,
            "confidence": confidence,
        }
