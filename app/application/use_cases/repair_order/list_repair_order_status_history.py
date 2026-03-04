from app.application.dtos.repair_order import RepairOrderStatusHistoryResult
from app.application.interfaces.repositories import IRepairOrderRepository


class ListRepairOrderStatusHistoryUseCase:
    def __init__(self, repo: IRepairOrderRepository) -> None:
        self._repo = repo

    async def execute(
        self, repair_order_id: str
    ) -> list[RepairOrderStatusHistoryResult]:
        return await self._repo.list_status_history(repair_order_id)
