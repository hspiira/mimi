"""Create supplier use case."""

from app.application.dtos.supplier import SupplierResult
from app.application.interfaces.repositories import ISupplierRepository


class CreateSupplierUseCase:
    """Creates a supplier via the repository."""

    def __init__(self, repo: ISupplierRepository) -> None:
        self._repo = repo

    async def execute(self, name: str) -> SupplierResult:
        """Create a supplier with the given name."""
        return await self._repo.create(name=name)
