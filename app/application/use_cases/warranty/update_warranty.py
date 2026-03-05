from app.application.dtos.warranty import WarrantyResult, WarrantyUpdate
from app.application.interfaces.repositories import IWarrantyRepository
from app.domain.exceptions import ValidationException


class UpdateWarrantyUseCase:
    def __init__(self, repo: IWarrantyRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: WarrantyUpdate) -> WarrantyResult | None:
        if data.start_date is not None and data.end_date is not None:
            if data.end_date < data.start_date:
                raise ValidationException(
                    "end_date must be >= start_date", field="end_date"
                )
        return await self._repo.update(id, data)
