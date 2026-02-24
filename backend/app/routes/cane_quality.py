from fastapi import APIRouter
from typing import List
from ..schemas.hackathon import QualitySummary, QualityOptimization
from ..services.quality_service import QualityService

router = APIRouter()


@router.get("/summary", response_model=QualitySummary)
async def get_summary():
    return QualityService.get_summary()

@router.get("/trend", response_model=List[float])
async def get_trend():
    return QualityService.get_trend()

@router.get("/vehicles")
async def get_vehicles():
    return QualityService.get_vehicles()

@router.post("/optimize", response_model=QualityOptimization)
async def optimize():
    return QualityService.optimize()
