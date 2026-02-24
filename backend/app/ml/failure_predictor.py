"""
Failure Predictor — Pluggable ML Model

Currently uses threshold-based scoring as a dummy model.
To plug in a real model:
1. Replace the __init__ body with model loading
2. Replace predict() with real inference

Interface contract:
    predict(temperature, vibration, runtime_hours) -> dict with keys:
        - failure_probability: float (0–1)
        - confidence: str
"""

from app.ml.base import BasePredictor

# Risk thresholds (tuned for sugar mill equipment)
TEMP_CRITICAL = 95.0   # °C
TEMP_HIGH     = 80.0
VIB_CRITICAL  = 8.5    # mm/s
VIB_HIGH      = 6.0
RUNTIME_MAX   = 8760   # Hours → 1 year without major service


class FailurePredictor(BasePredictor):
    version = "failure-dummy-v1.0"

    def predict(self, temperature: float, vibration: float, runtime_hours: float) -> dict:
        risk_score = 0.0

        # Temperature contribution
        if temperature >= TEMP_CRITICAL:
            risk_score += 0.40
        elif temperature >= TEMP_HIGH:
            risk_score += 0.20

        # Vibration contribution
        if vibration >= VIB_CRITICAL:
            risk_score += 0.35
        elif vibration >= VIB_HIGH:
            risk_score += 0.20

        # Runtime contribution
        runtime_ratio = min(runtime_hours / RUNTIME_MAX, 1.0)
        risk_score += runtime_ratio * 0.25

        failure_probability = round(min(risk_score, 1.0), 3)
        confidence = (
            "HIGH" if failure_probability >= 0.7
            else "MEDIUM" if failure_probability >= 0.4
            else "LOW"
        )

        return {
            "failure_probability": failure_probability,
            "confidence": confidence,
        }
