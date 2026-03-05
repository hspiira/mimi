"""List vendor contract SLAs use case."""

from app.application.dtos.vendor_contract import VendorSLAResult
from app.application.interfaces.repositories import IVendorContractRepository
from app.domain.exceptions import ResourceNotFoundException


class ListVendorContractSLAsUseCase:
    def __init__(self, repo: IVendorContractRepository) -> None:
        self._repo = repo

    async def execute(
        self, vendor_contract_id: str
    ) -> list[VendorSLAResult]:
        contract = await self._repo.get_by_id(vendor_contract_id)
        if contract is None:
            raise ResourceNotFoundException(
                "Vendor contract", vendor_contract_id
            )
        return await self._repo.list_slas(vendor_contract_id)
