from app.application.dtos.warranty import WarrantyCreate, WarrantyResult
from app.application.interfaces.repositories import IWarrantyRepository
from app.domain.exceptions import ValidationException


class CreateWarrantyUseCase:
    def __init__(self, repo: IWarrantyRepository) -> None:
        self._repo = repo

    async def execute(self, data: WarrantyCreate) -> WarrantyResult:
        if not (data.asset_id and data.asset_id.strip()):
            raise ValidationException("Asset required", field="asset_id")
        if data.end_date < data.start_date:
            raise ValidationException(
                "end_date must be >= start_date", field="end_date"
            )
        if not (data.status and data.status.strip()):
            raise ValidationException("Status required", field="status")
        return await self._repo.create(data)
