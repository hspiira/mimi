"""Supplier domain entity.

Identity and core attributes for the procurement pipeline.
No infrastructure imports. Used when creating quotations and LPOs.
"""

from dataclasses import dataclass

from app.domain.enums import SupplierStatus


@dataclass(frozen=True, slots=True)
class Supplier:
    """Supplier in the procurement pipeline.

    Identity: id. Required: name, status. Optional contact, address,
    tax and currency for invoicing and reporting.
    """

    id: str
    name: str
    status: SupplierStatus
    code: str | None = None
    contact_email: str | None = None
    contact_phone: str | None = None
    address: str | None = None
    tax_id: str | None = None
    default_currency: str | None = None
    notes: str | None = None

    def __post_init__(self) -> None:
        if not (self.name and self.name.strip()):
            raise ValueError("Supplier name must be non-empty")
        if self.contact_email is not None and self.contact_email.strip() and "@" not in self.contact_email:
            raise ValueError("contact_email must be a valid email format")
        if self.default_currency is not None and len(self.default_currency.strip()) != 3:
            raise ValueError("default_currency must be a 3-letter ISO code")

    @property
    def is_active(self) -> bool:
        """True if supplier can be used for new quotations and LPOs."""
        return self.status == SupplierStatus.ACTIVE
