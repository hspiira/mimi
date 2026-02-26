"""Record audit event use case. Append-only."""

from app.application.dtos.audit_log import AuditLogEntry
from app.application.interfaces.repositories import IAuditLogRepository


class RecordAuditEventUseCase:
    """Records an audit log entry (append-only)."""

    def __init__(self, repo: IAuditLogRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        entity_type: str,
        entity_id: str,
        action: str,
        actor: str,
        details: dict | None = None,
    ) -> AuditLogEntry:
        """Append an audit entry."""
        return await self._repo.append(
            entity_type=entity_type,
            entity_id=entity_id,
            action=action,
            actor=actor,
            details=details,
        )
