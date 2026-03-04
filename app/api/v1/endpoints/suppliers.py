"""Supplier API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_supplier_use_case,
    get_list_suppliers_use_case,
    get_supplier_repository,
    get_supplier_repository_transactional,
    get_update_supplier_use_case,
)
from app.application.dtos.supplier import (
    SupplierCreate as SupplierCreateDTO,
    SupplierResult,
    SupplierUpdate as SupplierUpdateDTO,
)
from app.application.use_cases.supplier import (
    CreateSupplierUseCase,
    ListSuppliersUseCase,
    UpdateSupplierUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.supplier_repo import SupplierRepository
from app.schemas.supplier import SupplierCreate, SupplierResponse, SupplierUpdate

router = APIRouter()


def _to_response(dto: SupplierResult) -> SupplierResponse:
    """Map DTO to response schema."""
    return SupplierResponse(
        id=dto.id,
        name=dto.name,
        status=dto.status,
        code=dto.code,
        contact_email=dto.contact_email,
        contact_phone=dto.contact_phone,
        address=dto.address,
        tax_id=dto.tax_id,
        default_currency=dto.default_currency,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[SupplierResponse])
async def list_suppliers(
    use_case: Annotated[ListSuppliersUseCase, Depends(get_list_suppliers_use_case)],
) -> list[SupplierResponse]:
    """List all suppliers."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=SupplierResponse, status_code=201)
async def create_supplier(
    body: SupplierCreate,
    use_case: Annotated[CreateSupplierUseCase, Depends(get_create_supplier_use_case)],
) -> SupplierResponse:
    """Create a supplier. Name required; contact, address, tax and currency optional."""
    dto = await use_case.execute(
        SupplierCreateDTO(
            name=body.name,
            code=body.code,
            contact_email=body.contact_email,
            contact_phone=body.contact_phone,
            address=body.address,
            tax_id=body.tax_id,
            default_currency=body.default_currency,
            notes=body.notes,
        )
    )
    return _to_response(dto)


@router.get("/{supplier_id}", response_model=SupplierResponse)
async def get_supplier(
    supplier_id: str,
    repo: Annotated[SupplierRepository, Depends(get_supplier_repository)],
) -> SupplierResponse:
    """Get a supplier by id."""
    dto = await repo.get_by_id(supplier_id)
    if dto is None:
        raise ResourceNotFoundException("supplier", supplier_id)
    return _to_response(dto)


@router.patch("/{supplier_id}", response_model=SupplierResponse)
async def update_supplier(
    supplier_id: str,
    body: SupplierUpdate,
    use_case: Annotated[UpdateSupplierUseCase, Depends(get_update_supplier_use_case)],
) -> SupplierResponse:
    """Update a supplier. Only provided fields are updated."""
    dto = await use_case.execute(
        supplier_id,
        SupplierUpdateDTO(
            name=body.name,
            status=body.status,
            code=body.code,
            contact_email=body.contact_email,
            contact_phone=body.contact_phone,
            address=body.address,
            tax_id=body.tax_id,
            default_currency=body.default_currency,
            notes=body.notes,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("supplier", supplier_id)
    return _to_response(dto)
