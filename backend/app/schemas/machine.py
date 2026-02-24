import uuid
from datetime import datetime
from pydantic import BaseModel
from typing import Literal


class MachineResponse(BaseModel):
    id: uuid.UUID
    name: str
    temperature: float
    vibration: float
    runtime_hours: float
    status: Literal["OPERATIONAL", "WARNING", "CRITICAL", "OFFLINE"]
    last_updated: datetime

    model_config = {"from_attributes": True}


class MachineUpdateRequest(BaseModel):
    name: str
    temperature: float | None = None
    vibration: float | None = None
    runtime_hours: float | None = None
    status: Literal["OPERATIONAL", "WARNING", "CRITICAL", "OFFLINE"] | None = None


class MachineListResponse(BaseModel):
    machines: list[MachineResponse]
    total: int
