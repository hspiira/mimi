"""Update vendor contract use case."""

from app.application.dtos.vendor_contract import (
    VendorContractResult,
    VendorContractUpdate,
)
from app.application.interfaces.repositories import IVendorContractRepository
from app.domain.exceptions import ResourceNotFoundException


class UpdateVendorContractUseCase:
    def __init__(self, repo: IVendorContractRepository) -> None:
        self._repo = repo

    async def execute(
        self, id: str, data: VendorContractUpdate
    ) -> VendorContractResult:
        updated = await self._repo.update(id, data)
        if updated is None:
            raise ResourceNotFoundException("Vendor contract", id)
        return updated
