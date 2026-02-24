from fastapi import APIRouter
from ..schemas.hackathon import CopilotQuery, CopilotResponse
from ..services.copilot_service import CopilotService

router = APIRouter()


@router.post("/query", response_model=CopilotResponse)
async def query(payload: CopilotQuery):
    return CopilotService.query(payload.question)
