"""List vendor SLA instances use case."""

from app.application.dtos.vendor_contract import VendorSLAInstanceResult
from app.application.interfaces.repositories import (
    IVendorContractRepository,
    IVendorSLAInstanceRepository,
)
from app.domain.exceptions import ResourceNotFoundException


class ListVendorSLAInstancesUseCase:
    def __init__(
        self,
        instance_repo: IVendorSLAInstanceRepository,
        contract_repo: IVendorContractRepository,
    ) -> None:
        self._instance_repo = instance_repo
        self._contract_repo = contract_repo

    async def execute(
        self, vendor_sla_id: str
    ) -> list[VendorSLAInstanceResult]:
        sla = await self._contract_repo.get_sla_by_id(vendor_sla_id)
        if sla is None:
            raise ResourceNotFoundException("Vendor SLA", vendor_sla_id)
        return await self._instance_repo.list_by_sla_id(vendor_sla_id)
