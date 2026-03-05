"""List branches use case."""

from app.application.dtos.branch import BranchResult
from app.application.interfaces.repositories import IBranchRepository


class ListBranchesUseCase:
    """Lists branches via the repository."""

    def __init__(self, repo: IBranchRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[BranchResult]:
        """Return all branches."""
        return await self._repo.list()
