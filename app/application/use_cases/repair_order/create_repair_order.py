from app.application.dtos.repair_order import RepairOrderCreate, RepairOrderResult
from app.application.interfaces.repositories import IRepairOrderRepository
from app.domain.exceptions import ValidationException


class CreateRepairOrderUseCase:
    def __init__(self, repo: IRepairOrderRepository) -> None:
        self._repo = repo

    async def execute(self, data: RepairOrderCreate) -> RepairOrderResult:
        if not (data.repair_number and data.repair_number.strip()):
            raise ValidationException("Repair number required", field="repair_number")
        if not (data.asset_id and data.asset_id.strip()):
            raise ValidationException("Asset required", field="asset_id")
        if not (data.repair_type and data.repair_type.strip()):
            raise ValidationException("Repair type required", field="repair_type")
        return await self._repo.create(data)
