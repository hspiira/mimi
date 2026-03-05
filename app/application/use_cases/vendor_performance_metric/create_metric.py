"""Create vendor performance metric use case."""

from app.application.dtos.vendor_contract import (
    VendorPerformanceMetricCreate,
    VendorPerformanceMetricResult,
)
from app.application.interfaces.repositories import (
    IVendorPerformanceMetricRepository,
    IVendorRepository,
)
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreateVendorPerformanceMetricUseCase:
    def __init__(
        self,
        metric_repo: IVendorPerformanceMetricRepository,
        vendor_repo: IVendorRepository,
    ) -> None:
        self._metric_repo = metric_repo
        self._vendor_repo = vendor_repo

    async def execute(
        self, data: VendorPerformanceMetricCreate
    ) -> VendorPerformanceMetricResult:
        if not (data.metric_type and data.metric_type.strip()):
            raise ValidationException(
                "Metric type must be non-empty", field="metric_type"
            )
        if data.period_start > data.period_end:
            raise ValidationException(
                "Period start must be before or equal to period end",
                field="period_start",
            )
        vendor = await self._vendor_repo.get_by_id(data.vendor_id)
        if vendor is None:
            raise ResourceNotFoundException("Vendor", data.vendor_id)
        return await self._metric_repo.create(data)
