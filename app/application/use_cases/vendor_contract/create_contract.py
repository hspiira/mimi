"""Create vendor contract use case."""

from app.application.dtos.vendor_contract import (
    VendorContractCreate,
    VendorContractResult,
)
from app.application.interfaces.repositories import IVendorContractRepository
from app.domain.exceptions import ValidationException


class CreateVendorContractUseCase:
    def __init__(self, repo: IVendorContractRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: VendorContractCreate
    ) -> VendorContractResult:
        if not (data.contract_number and data.contract_number.strip()):
            raise ValidationException(
                "Contract number must be non-empty", field="contract_number"
            )
        if not data.vendor_id:
            raise ValidationException(
                "Vendor is required", field="vendor_id"
            )
        if not (data.contract_type and data.contract_type.strip()):
            raise ValidationException(
                "Contract type must be non-empty", field="contract_type"
            )
        if data.start_date > data.end_date:
            raise ValidationException(
                "Start date must be before or equal to end date",
                field="start_date",
            )
        return await self._repo.create(data)
