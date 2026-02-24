from pydantic import BaseModel
from typing import Literal


class ProcessStageResponse(BaseModel):
    stage_name: str
    status: Literal["OPERATIONAL", "WARNING", "CRITICAL", "OFFLINE", "IDLE"]
    load_percentage: float
    temperature: float
    remarks: str

    model_config = {"from_attributes": True}


class ProcessFlowResponse(BaseModel):
    stages: list[ProcessStageResponse]
    last_updated: str
