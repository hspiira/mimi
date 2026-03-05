from app.application.dtos.repair_order import (
    RepairSparePartUsageCreate,
    RepairSparePartUsageResult,
)
from app.application.interfaces.repositories import IRepairOrderRepository
from app.domain.exceptions import ValidationException


class CreateRepairSparePartUsageUseCase:
    def __init__(self, repo: IRepairOrderRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: RepairSparePartUsageCreate
    ) -> RepairSparePartUsageResult:
        if data.quantity <= 0:
            raise ValidationException("Quantity must be positive", field="quantity")
        return await self._repo.create_spare_part_usage(data)
