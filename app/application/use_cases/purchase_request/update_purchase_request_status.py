"""Update purchase request status use case. Uses domain entity transitions and events."""

from app.application.dtos.purchase_request import PurchaseRequestResult
from app.application.interfaces.repositories import (
    IDomainEventRepository,
    IPurchaseRequestRepository,
    IQuotationRepository,
)
from app.domain.enums import PurchaseRequestStatus
from app.domain.exceptions import ValidationException
from app.shared.utils import utc_now


class UpdatePurchaseRequestStatusUseCase:
    """Updates purchase request status via domain entity; persists events when applicable."""

    def __init__(
        self,
        repo: IPurchaseRequestRepository,
        quotation_repo: IQuotationRepository | None = None,
        event_repo: IDomainEventRepository | None = None,
    ) -> None:
        self._repo = repo
        self._quotation_repo = quotation_repo
        self._event_repo = event_repo

    async def execute(
        self,
        id: str,
        new_status: PurchaseRequestStatus,
    ) -> PurchaseRequestResult | None:
        """Update status via entity transition. Return result or None if not found. Persist domain event when applicable."""
        entity = await self._repo.get_entity_by_id(id)
        if entity is None:
            return None

        occurred_at = utc_now()
        event = None

        if new_status == PurchaseRequestStatus.SUBMITTED:
            new_entity, event = entity.submit(occurred_at)
        elif new_status == PurchaseRequestStatus.APPROVED:
            if self._quotation_repo is not None:
                accepted_count = await self._quotation_repo.count_accepted_by_purchase_request_id(id)
                if accepted_count < 1:
                    raise ValidationException(
                        "Purchase request cannot be approved without at least one accepted quotation",
                        field="status",
                    )
            new_entity, event = entity.approve(occurred_at)
        elif new_status == PurchaseRequestStatus.LPO_ISSUED:
            new_entity, event = entity.mark_lpo_issued(occurred_at)
        else:
            new_entity = entity.transition_to(new_status)

        await self._repo.update_from_entity(new_entity)
        if event is not None and self._event_repo is not None:
            await self._event_repo.add(event)

        return await self._repo.get_by_id(id)
