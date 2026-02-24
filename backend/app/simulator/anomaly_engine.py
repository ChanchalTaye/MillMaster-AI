import random
from datetime import datetime


class AnomalyEngine:
    """
    Randomized industrial fault generator for the Hackathon Demo.
    """

    @staticmethod
    def get_random_anomaly():
        anomalies = [
            {"type": "HIGH_VIBRATION", "severity": "CRITICAL", "message": "High vibration detected in Milling Unit 2"},
            {"type": "STEAM_IMBALANCE", "severity": "HIGH", "message": "Steam pressure fluctuation in Evaporator Body 1"},
            {"type": "PH_IMBALANCE", "severity": "MEDIUM", "message": "pH drop detected in Clarifier Tank A"},
            {"type": "TEMP_SPIKE", "severity": "HIGH", "message": "Temperature surge in Boiler Unit 1"},
            {"type": "PUMP_OVERLOAD", "severity": "MEDIUM", "message": "Pump Load exceeds 95% in Crystallizer A"},
        ]
        
        # 10% chance of triggering a random anomaly at any tick
        if random.random() < 0.10:
            return random.choice(anomalies)
        return None

    @staticmethod
    def get_ai_confidence(volatility_index: float):
        """
        AI confidence drops as metrics become more volatile.
        """
        base = 98.0
        reduction = volatility_index * 15.0
        return round(max(65.0, min(99.0, base - reduction)), 1)
