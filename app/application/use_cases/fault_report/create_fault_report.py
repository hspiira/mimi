from app.application.dtos.fault_report import FaultReportCreate, FaultReportResult
from app.application.interfaces.repositories import IFaultReportRepository
from app.domain.exceptions import ValidationException


class CreateFaultReportUseCase:
    def __init__(self, repo: IFaultReportRepository) -> None:
        self._repo = repo

    async def execute(self, data: FaultReportCreate) -> FaultReportResult:
        if not (data.fault_number and data.fault_number.strip()):
            raise ValidationException("Fault number required", field="fault_number")
        if not (data.asset_id and data.asset_id.strip()):
            raise ValidationException("Asset required", field="asset_id")
        if not (data.title and data.title.strip()):
            raise ValidationException("Title required", field="title")
        return await self._repo.create(data)
