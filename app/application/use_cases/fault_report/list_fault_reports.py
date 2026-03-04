from app.application.dtos.fault_report import FaultReportResult
from app.application.interfaces.repositories import IFaultReportRepository


class ListFaultReportsUseCase:
    def __init__(self, repo: IFaultReportRepository) -> None:
        self._repo = repo

    async def execute(self, asset_id: str | None = None) -> list[FaultReportResult]:
        return await self._repo.list(asset_id=asset_id)
