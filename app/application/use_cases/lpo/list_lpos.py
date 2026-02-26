"""List LPOs use case."""

from app.application.dtos.lpo import LpoResult
from app.application.interfaces.repositories import ILpoRepository


class ListLposUseCase:
    """Lists all LPOs."""

    def __init__(self, repo: ILpoRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[LpoResult]:
        """Return all LPOs."""
        return await self._repo.list()
