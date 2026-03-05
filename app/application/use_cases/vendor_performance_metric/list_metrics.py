"""List vendor performance metrics use case."""

from app.application.dtos.vendor_contract import VendorPerformanceMetricResult
from app.application.interfaces.repositories import (
    IVendorPerformanceMetricRepository,
    IVendorRepository,
)
from app.domain.exceptions import ResourceNotFoundException


class ListVendorPerformanceMetricsUseCase:
    def __init__(
        self,
        metric_repo: IVendorPerformanceMetricRepository,
        vendor_repo: IVendorRepository,
    ) -> None:
        self._metric_repo = metric_repo
        self._vendor_repo = vendor_repo

    async def execute(
        self, vendor_id: str
    ) -> list[VendorPerformanceMetricResult]:
        vendor = await self._vendor_repo.get_by_id(vendor_id)
        if vendor is None:
            raise ResourceNotFoundException("Vendor", vendor_id)
        return await self._metric_repo.list_by_vendor_id(vendor_id)
