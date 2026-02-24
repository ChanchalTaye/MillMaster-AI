from ..simulator.telemetry_simulator import simulator_engine


class QualityService:
    @staticmethod
    def get_summary():
        state = simulator_engine.get_state()
        return {
            "current_pol": state["pol_metrics"]["current_pol"],
            "avg_5min": state["pol_metrics"]["avg_5min"],
            "accuracy": state["pol_metrics"]["accuracy"],
            "confidence": state["ai_confidence"]
        }

    @staticmethod
    def get_trend():
        # Demo data for graph
        return [round(13.0 + (i * 0.1), 2) for i in range(10)]

    @staticmethod
    def get_vehicles():
        return [
            {"id": "VH-892", "source": "Farm-A", "pol": 14.1, "status": "UNLOADED"},
            {"id": "VH-412", "source": "Farm-B", "pol": 13.8, "status": "IN_QUEUE"},
            {"id": "VH-105", "source": "Farm-C", "pol": 14.3, "status": "IN_PROGRESS"},
        ]

    @staticmethod
    def optimize():
        return {
            "action": "Adjust milling pressure",
            "delta": "+4%",
            "expected_gain": "0.15% Pol"
        }
