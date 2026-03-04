"""Create cost center use case."""

from app.application.dtos.cost_center import CostCenterCreate, CostCenterResult
from app.application.interfaces.repositories import ICostCenterRepository
from app.domain.exceptions import ValidationException


class CreateCostCenterUseCase:
    """Creates a cost center. Code and name required."""

    def __init__(self, repo: ICostCenterRepository) -> None:
        self._repo = repo

    async def execute(self, data: CostCenterCreate) -> CostCenterResult:
        if not (data.code and data.code.strip()):
            raise ValidationException(
                "Cost center code must be non-empty", field="code"
            )
        if not (data.name and data.name.strip()):
            raise ValidationException(
                "Cost center name must be non-empty", field="name"
            )
        return await self._repo.create(data)
