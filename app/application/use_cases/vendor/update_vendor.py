"""Update vendor use case."""

from app.application.dtos.vendor import VendorResult, VendorUpdate
from app.application.interfaces.repositories import IVendorRepository
from app.domain.exceptions import ValidationException


class UpdateVendorUseCase:
    """Updates a vendor by id. Only provided fields are updated."""

    def __init__(self, repo: IVendorRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: VendorUpdate) -> VendorResult | None:
        if data.code is not None and not data.code.strip():
            raise ValidationException("Vendor code must be non-empty", field="code")
        if data.legal_name is not None and not data.legal_name.strip():
            raise ValidationException(
                "Vendor legal name must be non-empty", field="legal_name"
            )
        if data.vendor_type is not None and not data.vendor_type.strip():
            raise ValidationException(
                "Vendor type must be non-empty", field="vendor_type"
            )
        return await self._repo.update(id, data)
