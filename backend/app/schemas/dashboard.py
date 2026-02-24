from pydantic import BaseModel
from typing import Literal


class DashboardSummaryResponse(BaseModel):
    total_cane_today: float
    avg_pol: float
    throughput: float
    automation_percentage: float
    health_index: float
    downtime_saved: float
    estimated_savings: float
    energy_usage: float
    system_status: Literal["LIVE", "WARNING", "CRITICAL"]

    model_config = {"from_attributes": True}
