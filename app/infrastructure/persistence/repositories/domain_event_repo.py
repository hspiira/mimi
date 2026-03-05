"""Domain event repository. Append-only persistence in same transaction as aggregate."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.events import DomainEvent
from app.infrastructure.persistence.models.domain_event import DomainEventRecord
from app.shared.utils import generate_cuid


class DomainEventRepository:
    """Persists domain events. Call add() within the same transaction as aggregate updates."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, event: DomainEvent) -> None:
        """Append a domain event. Must be called within an active transaction."""
        action = event.payload.get("action", "changed")
        record = DomainEventRecord(
            id=generate_cuid(),
            entity_type=event.entity_type,
            entity_id=event.entity_id,
            action=action,
            occurred_at=event.occurred_at,
            payload=dict(event.payload),
        )
        self._session.add(record)
