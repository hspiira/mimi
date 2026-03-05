"""List vendor contracts use case."""

from app.application.dtos.vendor_contract import VendorContractResult
from app.application.interfaces.repositories import IVendorContractRepository


class ListVendorContractsUseCase:
    def __init__(self, repo: IVendorContractRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        vendor_id: str | None = None,
        status: str | None = None,
    ) -> list[VendorContractResult]:
        return await self._repo.list(
            vendor_id=vendor_id,
            status=status,
        )
