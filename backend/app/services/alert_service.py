import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete

from app.models.alert import Alert
from app.models.activity_log import ActivityLog
from app.schemas.alert import AlertCreate, AlertResponse, AlertListResponse
from app.schemas.activity_log import ActivityLogListResponse, ActivityLogResponse


class AlertService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_alerts(
        self,
        severity: str | None = None,
        unresolved_only: bool = True,
        limit: int = 50,
    ) -> AlertListResponse:
        query = select(Alert).order_by(Alert.timestamp.desc()).limit(limit)
        if severity:
            query = query.where(Alert.severity == severity.upper())
        if unresolved_only:
            query = query.where(Alert.is_resolved == False)  # noqa: E712

        result = await self.db.execute(query)
        alerts = result.scalars().all()
        return AlertListResponse(
            alerts=[AlertResponse.model_validate(a) for a in alerts],
            total=len(alerts),
        )

    async def create_alert(self, payload: AlertCreate) -> AlertResponse:
        alert = Alert(
            type=payload.type.upper(),
            message=payload.message,
            severity=payload.severity,
            action_required=payload.action_required,
        )
        self.db.add(alert)
        await self.db.flush()
        await self.db.refresh(alert)
        return AlertResponse.model_validate(alert)

    async def delete_alert(self, alert_id: uuid.UUID) -> bool:
        result = await self.db.execute(
            delete(Alert).where(Alert.id == alert_id).returning(Alert.id)
        )
        return result.scalar_one_or_none() is not None

    # ── Activity Log ────────────────────────────────────────────
    async def get_activity_logs(
        self,
        limit: int = 20,
        source: str | None = None,
    ) -> ActivityLogListResponse:
        query = select(ActivityLog).order_by(ActivityLog.timestamp.desc()).limit(limit)
        if source:
            query = query.where(ActivityLog.source == source)

        result = await self.db.execute(query)
        logs = result.scalars().all()
        return ActivityLogListResponse(
            logs=[ActivityLogResponse.model_validate(l) for l in logs],
            total=len(logs),
        )
