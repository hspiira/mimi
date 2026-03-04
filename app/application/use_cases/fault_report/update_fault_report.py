from app.application.dtos.fault_report import FaultReportResult, FaultReportUpdate
from app.application.interfaces.repositories import IFaultReportRepository
from app.domain.exceptions import ValidationException


class UpdateFaultReportUseCase:
    def __init__(self, repo: IFaultReportRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: FaultReportUpdate) -> FaultReportResult | None:
        if data.title is not None and not data.title.strip():
            raise ValidationException("Title must be non-empty", field="title")
        return await self._repo.update(id, data)
