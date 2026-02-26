"""List suppliers use case."""

from app.application.dtos.supplier import SupplierResult
from app.application.interfaces.repositories import ISupplierRepository


class ListSuppliersUseCase:
    """Lists suppliers via the repository."""

    def __init__(self, repo: ISupplierRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[SupplierResult]:
        """Return all suppliers."""
        return await self._repo.list()
