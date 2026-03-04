from app.application.dtos.spare_part import SparePartCreate, SparePartResult
from app.application.interfaces.repositories import ISparePartRepository
from app.domain.exceptions import ValidationException


class CreateSparePartUseCase:
    def __init__(self, repo: ISparePartRepository) -> None:
        self._repo = repo

    async def execute(self, data: SparePartCreate) -> SparePartResult:
        if not (data.code and data.code.strip()):
            raise ValidationException("Code must be non-empty", field="code")
        if not (data.name and data.name.strip()):
            raise ValidationException("Name must be non-empty", field="name")
        if not (data.unit_of_measure and data.unit_of_measure.strip()):
            raise ValidationException("Unit of measure required", field="unit_of_measure")
        return await self._repo.create(data)
