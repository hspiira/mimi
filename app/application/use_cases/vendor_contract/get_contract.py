"""Get vendor contract by id use case."""

from app.application.dtos.vendor_contract import VendorContractResult
from app.application.interfaces.repositories import IVendorContractRepository
from app.domain.exceptions import ResourceNotFoundException


class GetVendorContractUseCase:
    def __init__(self, repo: IVendorContractRepository) -> None:
        self._repo = repo

    async def execute(self, id: str) -> VendorContractResult:
        contract = await self._repo.get_by_id(id)
        if contract is None:
            raise ResourceNotFoundException("Vendor contract", id)
        return contract
