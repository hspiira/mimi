"""List vendors use case."""

from app.application.dtos.vendor import VendorResult
from app.application.interfaces.repositories import IVendorRepository


class ListVendorsUseCase:
    """Lists vendors via the repository."""

    def __init__(self, repo: IVendorRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[VendorResult]:
        """Return all vendors."""
        return await self._repo.list()
