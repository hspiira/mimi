"""List audit log use case."""

from app.application.dtos.audit_log import AuditLogEntry
from app.application.interfaces.repositories import IAuditLogRepository


class ListAuditLogUseCase:
    """Lists audit log entries, optionally filtered by entity."""

    def __init__(self, repo: IAuditLogRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        entity_type: str | None = None,
        entity_id: str | None = None,
        limit: int = 100,
    ) -> list[AuditLogEntry]:
        """Return audit entries, most recent first."""
        return await self._repo.list_by_entity(
            entity_type=entity_type,
            entity_id=entity_id,
            limit=limit,
        )
