from fastapi import APIRouter
from typing import List, Dict
from ..schemas.hackathon import AnalyticsSummary
from ..services.analytics_service import AnalyticsService

router = APIRouter()


@router.get("/summary", response_model=AnalyticsSummary)
async def get_summary():
    return AnalyticsService.get_summary()

@router.get("/daily-tonnage")
async def get_daily_tonnage():
    return AnalyticsService.get_daily_tonnage()

@router.get("/efficiency")
async def get_efficiency():
    return AnalyticsService.get_efficiency()
