"""Update supplier use case."""

from app.application.dtos.supplier import SupplierResult, SupplierUpdate
from app.application.interfaces.repositories import ISupplierRepository
from app.domain.exceptions import ValidationException


class UpdateSupplierUseCase:
    """Updates a supplier by id. Only provided fields are updated."""

    def __init__(self, repo: ISupplierRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: SupplierUpdate) -> SupplierResult | None:
        """Update supplier; return updated result or None if not found."""
        if data.name is not None and not data.name.strip():
            raise ValidationException(
                "Supplier name must be non-empty",
                field="name",
            )
        if (
            data.contact_email is not None
            and data.contact_email.strip()
            and "@" not in data.contact_email
        ):
            raise ValidationException(
                "contact_email must be a valid email format",
                field="contact_email",
            )
        if (
            data.default_currency is not None
            and data.default_currency.strip()
            and len(data.default_currency.strip()) != 3
        ):
            raise ValidationException(
                "default_currency must be a 3-letter ISO code",
                field="default_currency",
            )
        return await self._repo.update(id, data)
