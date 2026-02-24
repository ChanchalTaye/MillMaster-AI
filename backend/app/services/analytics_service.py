from ..simulator.telemetry_simulator import simulator_engine


class AnalyticsService:
    @staticmethod
    def get_summary():
        state = simulator_engine.get_state()
        return {
            "live_revenue": round(state["revenue"], 0),
            "production_increase": state["production_increase"],
            "roi_payback": "1.4 Years",
            "carbon_reduction": state["carbon_reduction"],
            "efficiency": 94.2
        }

    @staticmethod
    def get_daily_tonnage():
        state = simulator_engine.get_state()
        return {
            "crushed": 2450,
            "target": 2500,
            "percentage": state["tonnage_vs_target"]
        }

    @staticmethod
    def get_efficiency():
        return [
            {"section": "Milling", "efficiency": 96.5, "loss": 1.2},
            {"section": "Clarification", "efficiency": 98.2, "loss": 0.5},
            {"section": "Boiling", "efficiency": 92.1, "loss": 4.5},
        ]
