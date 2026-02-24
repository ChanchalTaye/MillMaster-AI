import uuid
from datetime import datetime
from pydantic import BaseModel
from typing import Literal


class ActivityLogResponse(BaseModel):
    id: uuid.UUID
    action: str
    performed_by: str
    source: Literal["AI", "human"]
    timestamp: datetime

    model_config = {"from_attributes": True}


class ActivityLogListResponse(BaseModel):
    logs: list[ActivityLogResponse]
    total: int
