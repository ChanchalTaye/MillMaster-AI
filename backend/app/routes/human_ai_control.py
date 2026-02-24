from fastapi import APIRouter
from ..services.control_service import ControlService

router = APIRouter()


@router.get("/matrix")
async def get_matrix():
    return ControlService.get_matrix()

@router.post("/override/{section}")
async def override(section: str):
    return ControlService.override(section)

@router.post("/restore-ai/{section}")
async def restore_ai(section: str):
    return ControlService.restore_ai(section)
