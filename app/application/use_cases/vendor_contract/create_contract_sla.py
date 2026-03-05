"""Create vendor contract SLA use case."""

from app.application.dtos.vendor_contract import (
    VendorSLACreate,
    VendorSLAResult,
)
from app.application.interfaces.repositories import IVendorContractRepository
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreateVendorContractSLAUseCase:
    def __init__(self, repo: IVendorContractRepository) -> None:
        self._repo = repo

    async def execute(self, data: VendorSLACreate) -> VendorSLAResult:
        if not (data.sla_type and data.sla_type.strip()):
            raise ValidationException(
                "SLA type must be non-empty", field="sla_type"
            )
        contract = await self._repo.get_by_id(data.vendor_contract_id)
        if contract is None:
            raise ResourceNotFoundException(
                "Vendor contract", data.vendor_contract_id
            )
        return await self._repo.create_sla(data)
