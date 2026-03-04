"""Vendor API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_vendor_use_case,
    get_list_vendors_use_case,
    get_update_vendor_use_case,
    get_vendor_repository,
)
from app.application.dtos.vendor import (
    VendorCreate as VendorCreateDTO,
    VendorUpdate as VendorUpdateDTO,
)
from app.application.use_cases.vendor import (
    CreateVendorUseCase,
    ListVendorsUseCase,
    UpdateVendorUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.vendor_repo import VendorRepository
from app.schemas.vendor import VendorCreate, VendorResponse, VendorUpdate

router = APIRouter()


def _to_response(dto):
    return VendorResponse(
        id=dto.id,
        code=dto.code,
        legal_name=dto.legal_name,
        display_name=dto.display_name,
        vendor_type=dto.vendor_type,
        tax_id=dto.tax_id,
        registration_number=dto.registration_number,
        address_line_1=dto.address_line_1,
        address_line_2=dto.address_line_2,
        city=dto.city,
        state_region=dto.state_region,
        postal_code=dto.postal_code,
        country_iso=dto.country_iso,
        primary_contact_name=dto.primary_contact_name,
        primary_contact_email=dto.primary_contact_email,
        primary_contact_phone=dto.primary_contact_phone,
        payment_terms_days=dto.payment_terms_days,
        default_currency=dto.default_currency,
        bank_account_iban=dto.bank_account_iban,
        bank_account_swift=dto.bank_account_swift,
        is_active=dto.is_active,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[VendorResponse])
async def list_vendors(
    use_case: Annotated[ListVendorsUseCase, Depends(get_list_vendors_use_case)],
) -> list[VendorResponse]:
    """List all vendors."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=VendorResponse, status_code=201)
async def create_vendor(
    body: VendorCreate,
    use_case: Annotated[CreateVendorUseCase, Depends(get_create_vendor_use_case)],
) -> VendorResponse:
    """Create a vendor. Code, legal_name and vendor_type required."""
    dto = await use_case.execute(
        VendorCreateDTO(
            code=body.code,
            legal_name=body.legal_name,
            vendor_type=body.vendor_type.value,
            display_name=body.display_name,
            tax_id=body.tax_id,
            registration_number=body.registration_number,
            address_line_1=body.address_line_1,
            address_line_2=body.address_line_2,
            city=body.city,
            state_region=body.state_region,
            postal_code=body.postal_code,
            country_iso=body.country_iso,
            primary_contact_name=body.primary_contact_name,
            primary_contact_email=body.primary_contact_email,
            primary_contact_phone=body.primary_contact_phone,
            payment_terms_days=body.payment_terms_days,
            default_currency=body.default_currency,
            bank_account_iban=body.bank_account_iban,
            bank_account_swift=body.bank_account_swift,
            is_active=body.is_active,
            notes=body.notes,
        )
    )
    return _to_response(dto)


@router.get("/{vendor_id}", response_model=VendorResponse)
async def get_vendor(
    vendor_id: str,
    repo: Annotated[VendorRepository, Depends(get_vendor_repository)],
) -> VendorResponse:
    """Get a vendor by id."""
    dto = await repo.get_by_id(vendor_id)
    if dto is None:
        raise ResourceNotFoundException("vendor", vendor_id)
    return _to_response(dto)


@router.patch("/{vendor_id}", response_model=VendorResponse)
async def update_vendor(
    vendor_id: str,
    body: VendorUpdate,
    use_case: Annotated[UpdateVendorUseCase, Depends(get_update_vendor_use_case)],
) -> VendorResponse:
    """Update a vendor. Only provided fields are updated."""
    dto = await use_case.execute(
        vendor_id,
        VendorUpdateDTO(
            code=body.code,
            legal_name=body.legal_name,
            vendor_type=body.vendor_type.value if body.vendor_type is not None else None,
            display_name=body.display_name,
            tax_id=body.tax_id,
            registration_number=body.registration_number,
            address_line_1=body.address_line_1,
            address_line_2=body.address_line_2,
            city=body.city,
            state_region=body.state_region,
            postal_code=body.postal_code,
            country_iso=body.country_iso,
            primary_contact_name=body.primary_contact_name,
            primary_contact_email=body.primary_contact_email,
            primary_contact_phone=body.primary_contact_phone,
            payment_terms_days=body.payment_terms_days,
            default_currency=body.default_currency,
            bank_account_iban=body.bank_account_iban,
            bank_account_swift=body.bank_account_swift,
            is_active=body.is_active,
            notes=body.notes,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("vendor", vendor_id)
    return _to_response(dto)
