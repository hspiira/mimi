from app.application.dtos.repair_order import RepairOrderResult, RepairOrderUpdate
from app.application.interfaces.repositories import IRepairOrderRepository


class UpdateRepairOrderUseCase:
    def __init__(self, repo: IRepairOrderRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: RepairOrderUpdate) -> RepairOrderResult | None:
        return await self._repo.update(id, data)
