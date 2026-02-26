"""List delivery notes by LPO use case."""

from app.application.dtos.delivery_note import DeliveryNoteResult
from app.application.interfaces.repositories import IDeliveryNoteRepository


class ListDeliveryNotesByLpoUseCase:
    """Lists delivery notes for an LPO."""

    def __init__(self, repo: IDeliveryNoteRepository) -> None:
        self._repo = repo

    async def execute(self, lpo_id: str) -> list[DeliveryNoteResult]:
        """Return all delivery notes for the LPO."""
        return await self._repo.list_by_lpo_id(lpo_id)
