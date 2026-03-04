"""Update cost center use case."""

from app.application.dtos.cost_center import CostCenterResult, CostCenterUpdate
from app.application.interfaces.repositories import ICostCenterRepository
from app.domain.exceptions import ValidationException


class UpdateCostCenterUseCase:
    """Updates a cost center by id. Only provided fields are updated."""

    def __init__(self, repo: ICostCenterRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: CostCenterUpdate) -> CostCenterResult | None:
        if data.code is not None and not data.code.strip():
            raise ValidationException(
                "Cost center code must be non-empty", field="code"
            )
        if data.name is not None and not data.name.strip():
            raise ValidationException(
                "Cost center name must be non-empty", field="name"
            )
        return await self._repo.update(id, data)
