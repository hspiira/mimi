from app.application.dtos.repair_order import RepairSparePartUsageResult
from app.application.interfaces.repositories import IRepairOrderRepository


class ListRepairSparePartUsageUseCase:
    def __init__(self, repo: IRepairOrderRepository) -> None:
        self._repo = repo

    async def execute(
        self, repair_order_id: str
    ) -> list[RepairSparePartUsageResult]:
        return await self._repo.list_spare_part_usage(repair_order_id)
