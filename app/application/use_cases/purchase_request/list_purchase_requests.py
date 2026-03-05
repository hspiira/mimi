"""List purchase requests use case."""

from app.application.dtos.purchase_request import PurchaseRequestResult
from app.application.interfaces.repositories import IPurchaseRequestRepository


class ListPurchaseRequestsUseCase:
    """Lists purchase requests via the repository."""

    def __init__(self, repo: IPurchaseRequestRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[PurchaseRequestResult]:
        """Return all purchase requests."""
        return await self._repo.list()
