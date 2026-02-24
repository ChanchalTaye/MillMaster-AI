from fastapi import APIRouter
from app.schemas.dashboard import DashboardSummaryResponse
from app.services.dashboard_service import DashboardService

router = APIRouter()


@router.get("/summary", response_model=DashboardSummaryResponse)
async def get_dashboard_summary():
    """
    Returns the live KPI snapshot for the dashboard.
    Cached in Redis for 30 seconds for real-time simulation.
    """
    service = DashboardService()
    return await service.get_summary()
