from ..simulator.telemetry_simulator import simulator_engine


class MaintenanceService:
    @staticmethod
    def get_health():
        state = simulator_engine.get_state()
        return state["machines"]

    @staticmethod
    def get_sensors():
        # Simulated drift telemetry
        return [
            {"id": "VIB-01", "name": "Vibration Sensor", "value": 2.4, "status": "NORMAL"},
            {"id": "TMP-01", "name": "Temp Sensor", "value": 85.5, "status": "NORMAL"},
            {"id": "PR-01", "name": "Pressure Sensor", "value": 65.2, "status": "NORMAL"},
        ]

    @staticmethod
    def get_anomalies():
        # Filter exceptions related to maintenance
        state = simulator_engine.get_state()
        return [e for e in state["active_exceptions"] if e["type"] in ["HIGH_VIBRATION", "TEMP_SPIKE"]]

    @staticmethod
    def schedule_outage(machine_id: str, date: str):
        return {"status": "scheduled", "machine": machine_id, "scheduled_at": date}
