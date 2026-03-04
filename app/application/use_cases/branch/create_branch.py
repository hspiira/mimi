"""Create branch use case."""

from app.application.dtos.branch import BranchCreate, BranchResult
from app.application.interfaces.repositories import IBranchRepository
from app.domain.exceptions import ValidationException


class CreateBranchUseCase:
    """Creates a branch. Code and name required."""

    def __init__(self, repo: IBranchRepository) -> None:
        self._repo = repo

    async def execute(self, data: BranchCreate) -> BranchResult:
        if not (data.code and data.code.strip()):
            raise ValidationException("Branch code must be non-empty", field="code")
        if not (data.name and data.name.strip()):
            raise ValidationException("Branch name must be non-empty", field="name")
        return await self._repo.create(data)
