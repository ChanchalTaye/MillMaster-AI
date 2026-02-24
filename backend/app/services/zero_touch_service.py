from ..simulator.telemetry_simulator import simulator_engine


class ZeroTouchService:
    @staticmethod
    def get_metrics():
        state = simulator_engine.get_state()
        return {
            "feed_rate": state["feed_rate"],
            "boiler_pressure": state["boiler_pressure"],
            "pump_load": state["pump_load"],
            "cryst_brix": state["cryst_brix"],
            "sugar_yield": state["sugar_yield"],
            "automation_index": state["automation_level"],
            "ai_confidence": state["ai_confidence"]
        }

    @staticmethod
    def get_process_status():
        state = simulator_engine.get_state()
        return {
            "mode": state["system_mode"],
            "health": 94.5,
            "automation_level": state["automation_level"],
            "active_nodes": 12
        }

    @staticmethod
    def get_exceptions():
        state = simulator_engine.get_state()
        return state["active_exceptions"]

    @staticmethod
    def intervene(process_id: str):
        # In a demo, we just simulate the intervention success
        return {"status": "success", "message": f"Manual override successful for node {process_id}"}
