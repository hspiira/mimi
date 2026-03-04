from app.application.dtos.spare_part import SparePartResult
from app.application.interfaces.repositories import ISparePartRepository


class ListSparePartsUseCase:
    def __init__(self, repo: ISparePartRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[SparePartResult]:
        return await self._repo.list()
