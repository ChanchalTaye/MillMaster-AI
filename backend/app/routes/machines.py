from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.machine import MachineListResponse, MachineResponse, MachineUpdateRequest
from app.services.machine_service import MachineService

router = APIRouter()


@router.get("", response_model=MachineListResponse)
async def get_machines(db: AsyncSession = Depends(get_db)):
    """Retrieve all machine telemetry for the monitoring module."""
    service = MachineService(db)
    return await service.get_all_machines()


@router.post("/update", response_model=MachineResponse)
async def update_machine(
    payload: MachineUpdateRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Update telemetry readings for a specific machine.
    Creates the machine record if it does not yet exist.
    """
    service = MachineService(db)
    machine = await service.update_machine(payload)
    if not machine:
        raise HTTPException(status_code=404, detail=f"Machine '{payload.name}' not found")
    return machine
