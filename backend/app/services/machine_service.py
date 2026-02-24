from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.machine import Machine
from app.schemas.machine import MachineListResponse, MachineResponse, MachineUpdateRequest


class MachineService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_machines(self) -> MachineListResponse:
        result = await self.db.execute(select(Machine).order_by(Machine.name))
        machines = result.scalars().all()
        return MachineListResponse(
            machines=[MachineResponse.model_validate(m) for m in machines],
            total=len(machines),
        )

    async def update_machine(self, payload: MachineUpdateRequest) -> MachineResponse | None:
        result = await self.db.execute(
            select(Machine).where(Machine.name == payload.name)
        )
        machine = result.scalar_one_or_none()

        if not machine:
            # Auto-create if not found
            machine = Machine(name=payload.name)
            self.db.add(machine)

        if payload.temperature is not None:
            machine.temperature = payload.temperature
        if payload.vibration is not None:
            machine.vibration = payload.vibration
        if payload.runtime_hours is not None:
            machine.runtime_hours = payload.runtime_hours
        if payload.status is not None:
            machine.status = payload.status
        machine.last_updated = datetime.utcnow()

        await self.db.flush()
        await self.db.refresh(machine)
        return MachineResponse.model_validate(machine)
