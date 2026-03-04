"""Warranty API."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_warranty_use_case,
    get_list_warranties_use_case,
    get_update_warranty_use_case,
    get_warranty_repository,
)
from app.application.dtos.warranty import (
    WarrantyCreate as WarrantyCreateDTO,
    WarrantyUpdate as WarrantyUpdateDTO,
)
from app.application.use_cases.warranty import (
    CreateWarrantyUseCase,
    ListWarrantiesUseCase,
    UpdateWarrantyUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.warranty_repo import WarrantyRepository
from app.schemas.warranty import WarrantyCreate, WarrantyResponse, WarrantyUpdate

router = APIRouter()


def _to_response(dto):
    return WarrantyResponse(
        id=dto.id,
        asset_id=dto.asset_id,
        vendor_id=dto.vendor_id,
        warranty_type=dto.warranty_type,
        start_date=dto.start_date,
        end_date=dto.end_date,
        status=dto.status,
        reference_number=dto.reference_number,
        terms=dto.terms,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[WarrantyResponse])
async def list_warranties(
    use_case: Annotated[ListWarrantiesUseCase, Depends(get_list_warranties_use_case)],
    asset_id: str | None = Query(None),
):
    dtos = await use_case.execute(asset_id=asset_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=WarrantyResponse, status_code=201)
async def create_warranty(
    body: WarrantyCreate,
    use_case: Annotated[CreateWarrantyUseCase, Depends(get_create_warranty_use_case)],
):
    dto = await use_case.execute(
        WarrantyCreateDTO(
            asset_id=body.asset_id,
            start_date=body.start_date,
            end_date=body.end_date,
            status=body.status,
            vendor_id=body.vendor_id,
            warranty_type=body.warranty_type,
            reference_number=body.reference_number,
            terms=body.terms,
        )
    )
    return _to_response(dto)


@router.get("/{warranty_id}", response_model=WarrantyResponse)
async def get_warranty(
    warranty_id: str,
    repo: Annotated[WarrantyRepository, Depends(get_warranty_repository)],
):
    dto = await repo.get_by_id(warranty_id)
    if dto is None:
        raise ResourceNotFoundException("warranty", warranty_id)
    return _to_response(dto)


@router.patch("/{warranty_id}", response_model=WarrantyResponse)
async def update_warranty(
    warranty_id: str,
    body: WarrantyUpdate,
    use_case: Annotated[UpdateWarrantyUseCase, Depends(get_update_warranty_use_case)],
):
    dto = await use_case.execute(
        warranty_id,
        WarrantyUpdateDTO(
            vendor_id=body.vendor_id,
            warranty_type=body.warranty_type,
            start_date=body.start_date,
            end_date=body.end_date,
            status=body.status,
            reference_number=body.reference_number,
            terms=body.terms,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("warranty", warranty_id)
    return _to_response(dto)
