"""Create supplier use case."""

from app.application.dtos.supplier import SupplierCreate, SupplierResult
from app.application.interfaces.repositories import ISupplierRepository
from app.domain.exceptions import ValidationException


class CreateSupplierUseCase:
    """Creates a supplier via the repository. Name required; status defaults to ACTIVE."""

    def __init__(self, repo: ISupplierRepository) -> None:
        self._repo = repo

    async def execute(self, data: SupplierCreate) -> SupplierResult:
        """Create a supplier. Validates name non-empty and optional email/currency format."""
        if not (data.name and data.name.strip()):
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
        return await self._repo.create(data)
