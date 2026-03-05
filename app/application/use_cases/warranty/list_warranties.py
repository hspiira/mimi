from app.application.dtos.warranty import WarrantyResult
from app.application.interfaces.repositories import IWarrantyRepository


class ListWarrantiesUseCase:
    def __init__(self, repo: IWarrantyRepository) -> None:
        self._repo = repo

    async def execute(self, asset_id: str | None = None) -> list[WarrantyResult]:
        return await self._repo.list(asset_id=asset_id)
