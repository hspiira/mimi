"""Update branch use case."""

from app.application.dtos.branch import BranchResult, BranchUpdate
from app.application.interfaces.repositories import IBranchRepository
from app.domain.exceptions import ValidationException


class UpdateBranchUseCase:
    """Updates a branch by id. Only provided fields are updated."""

    def __init__(self, repo: IBranchRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: BranchUpdate) -> BranchResult | None:
        if data.code is not None and not data.code.strip():
            raise ValidationException("Branch code must be non-empty", field="code")
        if data.name is not None and not data.name.strip():
            raise ValidationException("Branch name must be non-empty", field="name")
        return await self._repo.update(id, data)
