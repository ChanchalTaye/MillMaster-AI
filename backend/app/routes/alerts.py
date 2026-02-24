import uuid
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.alert import AlertCreate, AlertResponse, AlertListResponse
from app.services.alert_service import AlertService

router = APIRouter()


@router.get("", response_model=AlertListResponse)
async def list_alerts(
    severity: str | None = Query(None, description="Filter by severity: LOW, MEDIUM, HIGH, CRITICAL"),
    unresolved_only: bool = Query(True, description="Return only unresolved alerts"),
    limit: int = Query(50, le=200),
    db: AsyncSession = Depends(get_db),
):
    """Get all critical alerts for the dashboard alert panel."""
    service = AlertService(db)
    return await service.get_alerts(severity=severity, unresolved_only=unresolved_only, limit=limit)


@router.post("", response_model=AlertResponse, status_code=status.HTTP_201_CREATED)
async def create_alert(
    payload: AlertCreate,
    db: AsyncSession = Depends(get_db),
):
    """Create a new alert (from sensor systems or manual entry)."""
    service = AlertService(db)
    return await service.create_alert(payload)


@router.delete("/{alert_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_alert(
    alert_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """Dismiss/delete an alert by ID."""
    service = AlertService(db)
    deleted = await service.delete_alert(alert_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Alert {alert_id} not found")
