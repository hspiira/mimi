"""Vendor repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.vendor import VendorCreate, VendorResult, VendorUpdate
from app.infrastructure.persistence.models.vendor import Vendor


def _to_result(v: Vendor) -> VendorResult:
    return VendorResult(
        id=v.id,
        code=v.code,
        legal_name=v.legal_name,
        display_name=v.display_name,
        vendor_type=v.vendor_type,
        tax_id=v.tax_id,
        registration_number=v.registration_number,
        address_line_1=v.address_line_1,
        address_line_2=v.address_line_2,
        city=v.city,
        state_region=v.state_region,
        postal_code=v.postal_code,
        country_iso=v.country_iso,
        primary_contact_name=v.primary_contact_name,
        primary_contact_email=v.primary_contact_email,
        primary_contact_phone=v.primary_contact_phone,
        payment_terms_days=v.payment_terms_days,
        default_currency=v.default_currency,
        bank_account_iban=v.bank_account_iban,
        bank_account_swift=v.bank_account_swift,
        is_active=v.is_active,
        notes=v.notes,
        created_at=v.created_at,
        updated_at=v.updated_at,
    )


class VendorRepository:
    """Implements IVendorRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> VendorResult | None:
        result = await self._session.execute(select(Vendor).where(Vendor.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self) -> list[VendorResult]:
        result = await self._session.execute(select(Vendor).order_by(Vendor.legal_name))
        return [_to_result(v) for v in result.scalars().all()]

    async def create(self, data: VendorCreate) -> VendorResult:
        v = Vendor(
            code=data.code.strip(),
            legal_name=data.legal_name.strip(),
            vendor_type=data.vendor_type,
            display_name=data.display_name.strip() if data.display_name else None,
            tax_id=data.tax_id.strip() if data.tax_id else None,
            registration_number=data.registration_number.strip() if data.registration_number else None,
            address_line_1=data.address_line_1.strip() if data.address_line_1 else None,
            address_line_2=data.address_line_2.strip() if data.address_line_2 else None,
            city=data.city.strip() if data.city else None,
            state_region=data.state_region.strip() if data.state_region else None,
            postal_code=data.postal_code.strip() if data.postal_code else None,
            country_iso=data.country_iso.strip() if data.country_iso else None,
            primary_contact_name=data.primary_contact_name.strip() if data.primary_contact_name else None,
            primary_contact_email=data.primary_contact_email.strip() if data.primary_contact_email else None,
            primary_contact_phone=data.primary_contact_phone.strip() if data.primary_contact_phone else None,
            payment_terms_days=data.payment_terms_days,
            default_currency=data.default_currency.strip() if data.default_currency else None,
            bank_account_iban=data.bank_account_iban.strip() if data.bank_account_iban else None,
            bank_account_swift=data.bank_account_swift.strip() if data.bank_account_swift else None,
            is_active=data.is_active,
            notes=data.notes.strip() if data.notes else None,
        )
        self._session.add(v)
        await self._session.flush()
        return _to_result(v)

    async def update(self, id: str, data: VendorUpdate) -> VendorResult | None:
        result = await self._session.execute(select(Vendor).where(Vendor.id == id))
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.code is not None:
            row.code = data.code.strip()
        if data.legal_name is not None:
            row.legal_name = data.legal_name.strip()
        if data.display_name is not None:
            row.display_name = data.display_name.strip() or None
        if data.vendor_type is not None:
            row.vendor_type = data.vendor_type
        if data.tax_id is not None:
            row.tax_id = data.tax_id.strip() or None
        if data.registration_number is not None:
            row.registration_number = data.registration_number.strip() or None
        if data.address_line_1 is not None:
            row.address_line_1 = data.address_line_1.strip() or None
        if data.address_line_2 is not None:
            row.address_line_2 = data.address_line_2.strip() or None
        if data.city is not None:
            row.city = data.city.strip() or None
        if data.state_region is not None:
            row.state_region = data.state_region.strip() or None
        if data.postal_code is not None:
            row.postal_code = data.postal_code.strip() or None
        if data.country_iso is not None:
            row.country_iso = data.country_iso.strip() or None
        if data.primary_contact_name is not None:
            row.primary_contact_name = data.primary_contact_name.strip() or None
        if data.primary_contact_email is not None:
            row.primary_contact_email = data.primary_contact_email.strip() or None
        if data.primary_contact_phone is not None:
            row.primary_contact_phone = data.primary_contact_phone.strip() or None
        if data.payment_terms_days is not None:
            row.payment_terms_days = data.payment_terms_days
        if data.default_currency is not None:
            row.default_currency = data.default_currency.strip() or None
        if data.bank_account_iban is not None:
            row.bank_account_iban = data.bank_account_iban.strip() or None
        if data.bank_account_swift is not None:
            row.bank_account_swift = data.bank_account_swift.strip() or None
        if data.is_active is not None:
            row.is_active = data.is_active
        if data.notes is not None:
            row.notes = data.notes.strip() or None
        await self._session.flush()
        return _to_result(row)
