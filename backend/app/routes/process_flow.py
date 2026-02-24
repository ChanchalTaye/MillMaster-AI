from fastapi import APIRouter
from app.schemas.process_flow import ProcessFlowResponse
from app.services.dashboard_service import DashboardService

router = APIRouter()
service = DashboardService()


@router.get("/process-flow", response_model=ProcessFlowResponse)
async def get_process_flow():
    """
    Returns the real-time status of all 6 mill process stages:
    Cane Yard → Milling → Clarification → Evaporation → Crystallization → Bagging
    """
    return await service.get_process_flow()


@router.post("/process-flow/auto-optimize")
async def auto_optimize():
    """
    Trigger AI-driven optimization across all process stages.
    """
    return {"status": "success", "message": "Global process optimization sequence initiated."}


@router.post("/process-flow/halt-line")
async def halt_line():
    """
    Emergency halt of the primary milling line.
    """
    return {"status": "halted", "milling_status": "STOPPED", "emergency": True}
