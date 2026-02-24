from fastapi import APIRouter, Depends
from typing import List
from ..schemas.hackathon import ZeroTouchMetrics, ZeroTouchStatus, ExceptionItem, InterventionResponse
from ..services.zero_touch_service import ZeroTouchService

router = APIRouter()


@router.get("/metrics", response_model=ZeroTouchMetrics)
async def get_metrics():
    return ZeroTouchService.get_metrics()

@router.get("/process-status", response_model=ZeroTouchStatus)
async def get_status():
    return ZeroTouchService.get_process_status()

@router.get("/exceptions", response_model=List[ExceptionItem])
async def get_exceptions():
    return ZeroTouchService.get_exceptions()

@router.post("/intervene/{process_id}", response_model=InterventionResponse)
async def intervene(process_id: str):
    return ZeroTouchService.intervene(process_id)
