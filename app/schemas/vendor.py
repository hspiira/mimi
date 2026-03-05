"""Request/response schemas for vendor API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.domain.enums import VendorType


class VendorCreate(BaseModel):
    """Request body for creating a vendor."""

    code: str = Field(..., min_length=1, max_length=32)
    legal_name: str = Field(..., min_length=1, max_length=255)
    vendor_type: VendorType
    display_name: str | None = Field(None, max_length=255)
    tax_id: str | None = Field(None, max_length=64)
    registration_number: str | None = Field(None, max_length=64)
    address_line_1: str | None = Field(None, max_length=255)
    address_line_2: str | None = Field(None, max_length=255)
    city: str | None = Field(None, max_length=100)
    state_region: str | None = Field(None, max_length=100)
    postal_code: str | None = Field(None, max_length=20)
    country_iso: str | None = Field(None, max_length=3)
    primary_contact_name: str | None = Field(None, max_length=255)
    primary_contact_email: str | None = Field(None, max_length=255)
    primary_contact_phone: str | None = Field(None, max_length=64)
    payment_terms_days: int | None = None
    default_currency: str | None = Field(None, max_length=3)
    bank_account_iban: str | None = Field(None, max_length=64)
    bank_account_swift: str | None = Field(None, max_length=32)
    is_active: bool = True
    notes: str | None = None


class VendorUpdate(BaseModel):
    """Request body for partial update. Only provided fields are updated."""

    code: str | None = Field(None, min_length=1, max_length=32)
    legal_name: str | None = Field(None, min_length=1, max_length=255)
    vendor_type: VendorType | None = None
    display_name: str | None = Field(None, max_length=255)
    tax_id: str | None = Field(None, max_length=64)
    registration_number: str | None = Field(None, max_length=64)
    address_line_1: str | None = Field(None, max_length=255)
    address_line_2: str | None = Field(None, max_length=255)
    city: str | None = Field(None, max_length=100)
    state_region: str | None = Field(None, max_length=100)
    postal_code: str | None = Field(None, max_length=20)
    country_iso: str | None = Field(None, max_length=3)
    primary_contact_name: str | None = Field(None, max_length=255)
    primary_contact_email: str | None = Field(None, max_length=255)
    primary_contact_phone: str | None = Field(None, max_length=64)
    payment_terms_days: int | None = None
    default_currency: str | None = Field(None, max_length=3)
    bank_account_iban: str | None = Field(None, max_length=64)
    bank_account_swift: str | None = Field(None, max_length=32)
    is_active: bool | None = None
    notes: str | None = None


class VendorResponse(BaseModel):
    """Response body for a vendor."""

    model_config = ConfigDict(from_attributes=True)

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
