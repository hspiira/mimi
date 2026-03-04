"""Create vendor use case."""

from app.application.dtos.vendor import VendorCreate, VendorResult
from app.application.interfaces.repositories import IVendorRepository
from app.domain.exceptions import ValidationException


class CreateVendorUseCase:
    """Creates a vendor. Code, legal_name and vendor_type required."""

    def __init__(self, repo: IVendorRepository) -> None:
        self._repo = repo

    async def execute(self, data: VendorCreate) -> VendorResult:
        if not (data.code and data.code.strip()):
            raise ValidationException("Vendor code must be non-empty", field="code")
        if not (data.legal_name and data.legal_name.strip()):
            raise ValidationException(
                "Vendor legal name must be non-empty", field="legal_name"
            )
        if not (data.vendor_type and data.vendor_type.strip()):
            raise ValidationException(
                "Vendor type must be non-empty", field="vendor_type"
            )
        return await self._repo.create(data)
