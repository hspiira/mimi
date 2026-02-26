"""Audit log repository implementation. Append-only."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.audit_log import AuditLogEntry
from app.infrastructure.persistence.models.audit_log import AuditLog


def _to_entry(a: AuditLog) -> AuditLogEntry:
    """Map ORM to DTO."""
    return AuditLogEntry(
        id=a.id,
        entity_type=a.entity_type,
        entity_id=a.entity_id,
        action=a.action,
        actor=a.actor,
        created_at=a.created_at,
        details=a.details,
    )


class AuditLogRepository:
    """Implements IAuditLogRepository. Append-only."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def append(
        self,
        entity_type: str,
        entity_id: str,
        action: str,
        actor: str,
        details: dict | None = None,
    ) -> AuditLogEntry:
        """Append an audit log entry."""
        a = AuditLog(
            entity_type=entity_type,
            entity_id=entity_id,
            action=action,
            actor=actor,
            details=details,
        )
        self._session.add(a)
        await self._session.flush()
        return _to_entry(a)

    async def list_by_entity(
        self,
        entity_type: str | None = None,
        entity_id: str | None = None,
        limit: int = 100,
    ) -> list[AuditLogEntry]:
        """List audit entries, most recent first. Optional filter by entity."""
        q = select(AuditLog).order_by(AuditLog.created_at.desc()).limit(limit)
        if entity_type is not None:
            q = q.where(AuditLog.entity_type == entity_type)
        if entity_id is not None:
            q = q.where(AuditLog.entity_id == entity_id)
        result = await self._session.execute(q)
        rows = result.scalars().all()
        return [_to_entry(a) for a in rows]
