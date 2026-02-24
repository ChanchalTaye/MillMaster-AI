from ..simulator.telemetry_simulator import simulator_engine


class ControlService:
    @staticmethod
    def get_matrix():
        state = simulator_engine.get_state()
        return state["sections"]

    @staticmethod
    def override(section: str):
        state = simulator_engine.get_state()
        if section in state["sections"]:
            state["sections"][section]["mode"] = "MANUAL"
            state["sections"][section]["confidence"] = 0.0
            return {"status": "success", "section": section, "new_mode": "MANUAL"}
        return {"status": "error", "message": "Section not found"}

    @staticmethod
    def restore_ai(section: str):
        state = simulator_engine.get_state()
        if section in state["sections"]:
            state["sections"][section]["mode"] = "AUTONOMOUS"
            state["sections"][section]["confidence"] = 95.0
            return {"status": "success", "section": section, "new_mode": "AUTONOMOUS"}
        return {"status": "error", "message": "Section not found"}
