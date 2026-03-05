from app.application.dtos.spare_part import SparePartResult, SparePartUpdate
from app.application.interfaces.repositories import ISparePartRepository
from app.domain.exceptions import ValidationException


class UpdateSparePartUseCase:
    def __init__(self, repo: ISparePartRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: SparePartUpdate) -> SparePartResult | None:
        if data.code is not None and not data.code.strip():
            raise ValidationException("Code must be non-empty", field="code")
        if data.name is not None and not data.name.strip():
            raise ValidationException("Name must be non-empty", field="name")
        return await self._repo.update(id, data)
