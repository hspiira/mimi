"""List cost centers use case."""

from app.application.dtos.cost_center import CostCenterResult
from app.application.interfaces.repositories import ICostCenterRepository


class ListCostCentersUseCase:
    """Lists cost centers via the repository."""

    def __init__(self, repo: ICostCenterRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[CostCenterResult]:
        """Return all cost centers."""
        return await self._repo.list()
