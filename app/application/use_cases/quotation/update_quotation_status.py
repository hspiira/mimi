"""Update quotation status use case. Uses domain entity accept/reject and events."""

from app.application.dtos.quotation import QuotationResult
from app.application.interfaces.repositories import (
    IDomainEventRepository,
    IQuotationRepository,
)
from app.domain.enums import QuotationStatus
from app.shared.utils import utc_now


class UpdateQuotationStatusUseCase:
    """Updates quotation status via entity accept/reject; persists event on accept."""

    def __init__(
        self,
        repo: IQuotationRepository,
        event_repo: IDomainEventRepository | None = None,
    ) -> None:
        self._repo = repo
        self._event_repo = event_repo

    async def execute(
        self,
        id: str,
        new_status: QuotationStatus,
    ) -> QuotationResult | None:
        """Update status via entity; return result or None if not found."""
        entity = await self._repo.get_entity_by_id(id)
        if entity is None:
            return None

        event = None
        if new_status == QuotationStatus.ACCEPTED:
            new_entity, event = entity.accept(utc_now())
        elif new_status == QuotationStatus.REJECTED:
            new_entity = entity.reject()
        else:
            return await self._repo.update_status(id, new_status)

        await self._repo.update_from_entity(new_entity)
        if event is not None and self._event_repo is not None:
            await self._event_repo.add(event)
        return await self._repo.get_by_id(id)
