"""Create purchase request use case."""

from app.application.dtos.purchase_request import PurchaseRequestCreate, PurchaseRequestResult
from app.application.interfaces.repositories import IPurchaseRequestRepository


class CreatePurchaseRequestUseCase:
    """Creates a purchase request in DRAFT status."""

    def __init__(self, repo: IPurchaseRequestRepository) -> None:
        self._repo = repo

    async def execute(self, data: PurchaseRequestCreate) -> PurchaseRequestResult:
        """Create a purchase request (initial status DRAFT)."""
        return await self._repo.create(data)
