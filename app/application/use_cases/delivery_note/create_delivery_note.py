"""Create delivery note use case. Enforces delivered amount <= LPO amount via domain entity."""

from app.application.dtos.delivery_note import DeliveryNoteCreate, DeliveryNoteResult
from app.application.interfaces.repositories import IDeliveryNoteRepository, ILpoRepository
from app.domain.exceptions import ResourceNotFoundException, ValidationException
from app.domain.value_objects import Money


class CreateDeliveryNoteUseCase:
    """Creates a delivery note. Uses Lpo.validate_delivery_total for invariant."""

    def __init__(
        self,
        delivery_repo: IDeliveryNoteRepository,
        lpo_repo: ILpoRepository,
    ) -> None:
        self._delivery_repo = delivery_repo
        self._lpo_repo = lpo_repo

    async def execute(self, data: DeliveryNoteCreate) -> DeliveryNoteResult:
        """Create delivery note if total delivered + amount <= LPO amount (entity validation)."""
        if data.amount_minor <= 0:
            raise ValidationException(
                "Delivery amount must be positive",
                field="amount_minor",
            )
        lpo_entity = await self._lpo_repo.get_entity_by_id(data.lpo_id)
        if lpo_entity is None:
            raise ResourceNotFoundException("LPO", data.lpo_id)
        total_delivered_minor = await self._delivery_repo.sum_amount_by_lpo_id(data.lpo_id)
        current_delivered = Money(currency=data.currency, amount_minor=total_delivered_minor)
        additional = Money(currency=data.currency, amount_minor=data.amount_minor)
        lpo_entity.validate_delivery_total(current_delivered, additional)
        return await self._delivery_repo.create(data)
