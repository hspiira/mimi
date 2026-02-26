"""Create delivery note use case. Enforces delivered amount <= LPO amount."""

from app.application.dtos.delivery_note import DeliveryNoteCreate, DeliveryNoteResult
from app.application.interfaces.repositories import IDeliveryNoteRepository, ILpoRepository
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreateDeliveryNoteUseCase:
    """Creates a delivery note. Total delivered for LPO cannot exceed LPO amount."""

    def __init__(
        self,
        delivery_repo: IDeliveryNoteRepository,
        lpo_repo: ILpoRepository,
    ) -> None:
        self._delivery_repo = delivery_repo
        self._lpo_repo = lpo_repo

    async def execute(self, data: DeliveryNoteCreate) -> DeliveryNoteResult:
        """Create delivery note if total delivered + amount <= LPO amount."""
        if data.amount_minor <= 0:
            raise ValidationException(
                "Delivery amount must be positive",
                field="amount_minor",
            )
        lpo = await self._lpo_repo.get_by_id(data.lpo_id)
        if lpo is None:
            raise ResourceNotFoundException("LPO", data.lpo_id)
        if data.currency != lpo.currency:
            raise ValidationException(
                "Delivery currency must match LPO currency",
                field="currency",
            )
        total_delivered = await self._delivery_repo.sum_amount_by_lpo_id(data.lpo_id)
        if total_delivered + data.amount_minor > lpo.amount_minor:
            raise ValidationException(
                "Total delivered amount cannot exceed LPO amount",
                field="amount_minor",
            )
        return await self._delivery_repo.create(data)
