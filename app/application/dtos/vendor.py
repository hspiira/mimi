"""DTOs for vendor use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class VendorResult:
    """Vendor read-model."""

    id: str
    code: str
    legal_name: str
    display_name: str | None
    vendor_type: str
    tax_id: str | None
    registration_number: str | None
    address_line_1: str | None
    address_line_2: str | None
    city: str | None
    state_region: str | None
    postal_code: str | None
    country_iso: str | None
    primary_contact_name: str | None
    primary_contact_email: str | None
    primary_contact_phone: str | None
    payment_terms_days: int | None
    default_currency: str | None
    bank_account_iban: str | None
    bank_account_swift: str | None
    is_active: bool
    notes: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class VendorCreate:
    """Input for creating a vendor."""

    code: str
    legal_name: str
    vendor_type: str
    display_name: str | None = None
    tax_id: str | None = None
    registration_number: str | None = None
    address_line_1: str | None = None
    address_line_2: str | None = None
    city: str | None = None
    state_region: str | None = None
    postal_code: str | None = None
    country_iso: str | None = None
    primary_contact_name: str | None = None
    primary_contact_email: str | None = None
    primary_contact_phone: str | None = None
    payment_terms_days: int | None = None
    default_currency: str | None = None
    bank_account_iban: str | None = None
    bank_account_swift: str | None = None
    is_active: bool = True
    notes: str | None = None


@dataclass(frozen=True)
class VendorUpdate:
    """Input for updating a vendor. Only provided fields are updated."""

    code: str | None = None
    legal_name: str | None = None
    display_name: str | None = None
    vendor_type: str | None = None
    tax_id: str | None = None
    registration_number: str | None = None
    address_line_1: str | None = None
    address_line_2: str | None = None
    city: str | None = None
    state_region: str | None = None
    postal_code: str | None = None
    country_iso: str | None = None
    primary_contact_name: str | None = None
    primary_contact_email: str | None = None
    primary_contact_phone: str | None = None
    payment_terms_days: int | None = None
    default_currency: str | None = None
    bank_account_iban: str | None = None
    bank_account_swift: str | None = None
    is_active: bool | None = None
    notes: str | None = None
