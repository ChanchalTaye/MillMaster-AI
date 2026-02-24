from fastapi import APIRouter
from typing import List, Dict
from ..schemas.hackathon import MachineHealth, SensorStatus, ExceptionItem
from ..services.maintenance_service import MaintenanceService

router = APIRouter()


@router.get("/health", response_model=Dict[str, MachineHealth])
async def get_health():
    return MaintenanceService.get_health()

@router.get("/sensors", response_model=List[SensorStatus])
async def get_sensors():
    return MaintenanceService.get_sensors()

@router.get("/anomalies", response_model=List[ExceptionItem])
async def get_anomalies():
    return MaintenanceService.get_anomalies()

@router.post("/schedule-outage")
async def schedule_outage(machine_id: str, date: str):
    return MaintenanceService.schedule_outage(machine_id, date)
