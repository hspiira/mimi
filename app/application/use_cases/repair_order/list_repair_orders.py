from app.application.dtos.repair_order import RepairOrderResult
from app.application.interfaces.repositories import IRepairOrderRepository


class ListRepairOrdersUseCase:
    def __init__(self, repo: IRepairOrderRepository) -> None:
        self._repo = repo

    async def execute(self, asset_id: str | None = None) -> list[RepairOrderResult]:
        return await self._repo.list(asset_id=asset_id)
