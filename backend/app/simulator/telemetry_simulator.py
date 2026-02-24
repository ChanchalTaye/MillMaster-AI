import asyncio
import random
from datetime import datetime, timedelta
from typing import Dict, Any
from .anomaly_engine import AnomalyEngine


class TelemetrySimulator:
    """
    Background simulation engine for the SugarNXT Hackathon Demo.
    Standardized global state for all industrial modules.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(TelemetrySimulator, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
            
        self.state: Dict[str, Any] = {
            "last_update": datetime.now(),
            "feed_rate": 250.0,
            "boiler_pressure": 65.0,
            "pump_load": 82.0,
            "cryst_brix": 84.5,
            "sugar_yield": 12.2,
            "automation_level": 92.5,
            "ai_confidence": 98.2,
            "system_mode": "AUTONOMOUS",  # AUTONOMOUS, AI_ASSISTED, MANUAL
            "active_exceptions": [],
            "machines": {
                "mill_1": {"health": 95.0, "vibration": 1.2, "days_to_failure": 45},
                "boiler_1": {"health": 98.0, "vibration": 0.8, "days_to_failure": 120},
                "centrifuge_1": {"health": 88.0, "vibration": 4.5, "days_to_failure": 12},
            },
            "pol_metrics": {
                "current_pol": 13.5,
                "avg_5min": 13.4,
                "accuracy": 96.8,
            },
            "revenue": 5850000.0,
            "production_increase": 8.4,
            "carbon_reduction": 12.5,
            "tonnage_vs_target": 98.2,
            "sections": {
                "cane_yard": {"mode": "AUTONOMOUS", "confidence": 99.0},
                "milling": {"mode": "AUTONOMOUS", "confidence": 95.0},
                "boilers": {"mode": "AUTONOMOUS", "confidence": 97.5},
                "evaporation": {"mode": "AUTONOMOUS", "confidence": 94.2},
                "crystallization": {"mode": "AUTONOMOUS", "confidence": 91.0},
                "bagging": {"mode": "AUTONOMOUS", "confidence": 98.5},
            }
        }
        self.anomaly_engine = AnomalyEngine()
        self._initialized = True

    async def start_loop(self):
        """Starts the background simulation loop."""
        while True:
            try:
                self._update_telemetry()
                await asyncio.sleep(5)  # Update every 5 seconds
            except Exception as e:
                print(f"Simulation Error: {e}")
                await asyncio.sleep(5)

    def _update_telemetry(self):
        """Internal logic to fluctuate data points."""
        # 1. Fluctuate base metrics
        self.state["feed_rate"] = round(max(200, min(300, self.state["feed_rate"] + random.uniform(-5, 5))), 1)
        self.state["boiler_pressure"] = round(max(60, min(70, self.state["boiler_pressure"] + random.uniform(-1, 1))), 1)
        self.state["pump_load"] = round(max(60, min(100, self.state["pump_load"] + random.uniform(-2, 2))), 1)
        self.state["cryst_brix"] = round(max(80, min(90, self.state["cryst_brix"] + random.uniform(-0.5, 0.5))), 1)
        self.state["sugar_yield"] = round(max(10, min(15, self.state["sugar_yield"] + random.uniform(-0.1, 0.1))), 2)
        
        # 2. Update Revenue & ROI (increment logically)
        self.state["revenue"] += random.uniform(500, 2000)
        
        # 3. Check for Anomalies
        anomaly = self.anomaly_engine.get_random_anomaly()
        if anomaly:
            anomaly["id"] = f"EX-{random.randint(1000, 9999)}"
            anomaly["timestamp"] = datetime.now().isoformat()
            self.state["active_exceptions"].insert(0, anomaly)
            
            # Trim exceptions list
            if len(self.state["active_exceptions"]) > 10:
                self.state["active_exceptions"].pop()
                
            # Drop confidence if critical
            if anomaly["severity"] == "CRITICAL":
                self.state["ai_confidence"] = max(60, self.state["ai_confidence"] - 10)
        else:
            # Slow recovery of confidence
            self.state["ai_confidence"] = min(99.0, self.state["ai_confidence"] + 0.1)

        # 4. Update Section-wise confidence
        volatility = random.uniform(0, 0.5)
        for section in self.state["sections"]:
            if self.state["sections"][section]["mode"] == "AUTONOMOUS":
                self.state["sections"][section]["confidence"] = self.anomaly_engine.get_ai_confidence(volatility)

        self.state["last_update"] = datetime.now()

    def get_state(self):
        return self.state


# Global singleton instance
simulator_engine = TelemetrySimulator()
