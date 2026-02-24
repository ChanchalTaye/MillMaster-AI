from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.activity_log import ActivityLogListResponse
from app.services.alert_service import AlertService

router = APIRouter()


@router.get("", response_model=ActivityLogListResponse)
async def get_activity_log(
    limit: int = Query(20, le=100),
    source: str | None = Query(None, description="Filter by source: AI or human"),
    db: AsyncSession = Depends(get_db),
):
    """Get the recent activity log shown on the dashboard."""
    service = AlertService(db)
    return await service.get_activity_logs(limit=limit, source=source)
