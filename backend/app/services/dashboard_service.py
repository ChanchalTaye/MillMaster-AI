import random
from datetime import datetime
from app.schemas.dashboard import DashboardSummaryResponse
from app.schemas.process_flow import ProcessFlowResponse, ProcessStageResponse
from ..simulator.telemetry_simulator import simulator_engine


class DashboardService:
    """
    Aggregates KPI metrics for the dashboard summary and process flow.
    Consumes live state from the TelemetrySimulator engine.
    """

    async def get_summary(self) -> DashboardSummaryResponse:
        state = simulator_engine.get_state()
        
        # Cross-calculate system status
        health_index = round(random.uniform(88.0, 98.0), 1)
        if health_index >= 90:
            status = "LIVE"
        elif health_index >= 75:
            status = "WARNING"
        else:
            status = "CRITICAL"

        return DashboardSummaryResponse(
            total_cane_today=4021.5 + (random.uniform(0, 100)), # Cumulative simulation
            avg_pol=state["pol_metrics"]["current_pol"],
            throughput=state["feed_rate"],
            automation_percentage=state["automation_level"],
            health_index=health_index,
            downtime_saved=2.8,
            estimated_savings=61250.0,
            energy_usage=1987.3,
            system_status=status,
        )

    async def get_process_flow(self) -> ProcessFlowResponse:
        state = simulator_engine.get_state()
        stages_config = [
            {"name": "Cane Yard", "slug": "cane_yard", "temp": 35.0},
            {"name": "Milling", "slug": "milling", "temp": 68.0},
            {"name": "Clarification", "slug": "clarification", "temp": 102.0},
            {"name": "Evaporation", "slug": "evaporation", "temp": 115.0},
            {"name": "Crystallization", "slug": "crystallization", "temp": 78.0},
            {"name": "Bagging", "slug": "bagging", "temp": 42.0},
        ]

        stages = []
        for stage in stages_config:
            # Use appropriate metrics based on stage
            load = state["feed_rate"] / 3.0 if stage["slug"] == "milling" else random.uniform(70, 85)
            
            if load >= 90:
                status = "WARNING"
                remarks = "High load — AI optimizing..."
            else:
                status = "OPERATIONAL"
                remarks = "Running normally"

            stages.append(
                ProcessStageResponse(
                    stage_name=stage["slug"],
                    status=status,
                    load_percentage=round(load, 1),
                    temperature=round(stage["temp"] + random.uniform(-2, 2), 1),
                    remarks=remarks,
                )
            )

        return ProcessFlowResponse(
            stages=stages,
            last_updated=datetime.utcnow().isoformat(),
        )
