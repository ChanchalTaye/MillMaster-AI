import uuid
from datetime import datetime
from pydantic import BaseModel
from typing import Literal


class AlertCreate(BaseModel):
    type: str
    message: str
    severity: Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"] = "MEDIUM"
    action_required: bool = False


class AlertResponse(BaseModel):
    id: uuid.UUID
    type: str
    message: str
    severity: str
    action_required: bool
    is_resolved: bool
    timestamp: datetime

    model_config = {"from_attributes": True}


class AlertListResponse(BaseModel):
    alerts: list[AlertResponse]
    total: int
