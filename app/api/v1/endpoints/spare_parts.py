"""Spare part API."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_spare_part_use_case,
    get_list_spare_parts_use_case,
    get_spare_part_repository,
    get_update_spare_part_use_case,
)
from app.application.dtos.spare_part import (
    SparePartCreate as SparePartCreateDTO,
    SparePartUpdate as SparePartUpdateDTO,
)
from app.application.use_cases.spare_part import (
    CreateSparePartUseCase,
    ListSparePartsUseCase,
    UpdateSparePartUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.spare_part_repo import (
    SparePartRepository,
)
from app.schemas.spare_part import (
    SparePartCreate,
    SparePartResponse,
    SparePartUpdate,
)

router = APIRouter()


def _to_response(dto):
    return SparePartResponse(
        id=dto.id,
        code=dto.code,
        name=dto.name,
        description=dto.description,
        part_number=dto.part_number,
        category_id=dto.category_id,
        unit_of_measure=dto.unit_of_measure,
        reorder_level=dto.reorder_level,
        quantity_on_hand=dto.quantity_on_hand,
        branch_id=dto.branch_id,
        standard_cost_amount=dto.standard_cost_amount,
        standard_cost_currency=dto.standard_cost_currency,
        is_active=dto.is_active,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[SparePartResponse])
async def list_spare_parts(
    use_case: Annotated[ListSparePartsUseCase, Depends(get_list_spare_parts_use_case)],
):
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=SparePartResponse, status_code=201)
async def create_spare_part(
    body: SparePartCreate,
    use_case: Annotated[CreateSparePartUseCase, Depends(get_create_spare_part_use_case)],
):
    dto = await use_case.execute(
        SparePartCreateDTO(
            code=body.code,
            name=body.name,
            unit_of_measure=body.unit_of_measure,
            description=body.description,
            part_number=body.part_number,
            category_id=body.category_id,
            reorder_level=body.reorder_level,
            quantity_on_hand=body.quantity_on_hand,
            branch_id=body.branch_id,
            standard_cost_amount=body.standard_cost_amount,
            standard_cost_currency=body.standard_cost_currency,
            is_active=body.is_active,
        )
    )
    return _to_response(dto)


@router.get("/{spare_part_id}", response_model=SparePartResponse)
async def get_spare_part(
    spare_part_id: str,
    repo: Annotated[SparePartRepository, Depends(get_spare_part_repository)],
):
    dto = await repo.get_by_id(spare_part_id)
    if dto is None:
        raise ResourceNotFoundException("spare_part", spare_part_id)
    return _to_response(dto)


@router.patch("/{spare_part_id}", response_model=SparePartResponse)
async def update_spare_part(
    spare_part_id: str,
    body: SparePartUpdate,
    use_case: Annotated[UpdateSparePartUseCase, Depends(get_update_spare_part_use_case)],
):
    dto = await use_case.execute(
        spare_part_id,
        SparePartUpdateDTO(
            code=body.code,
            name=body.name,
            description=body.description,
            part_number=body.part_number,
            category_id=body.category_id,
            unit_of_measure=body.unit_of_measure,
            reorder_level=body.reorder_level,
            quantity_on_hand=body.quantity_on_hand,
            branch_id=body.branch_id,
            standard_cost_amount=body.standard_cost_amount,
            standard_cost_currency=body.standard_cost_currency,
            is_active=body.is_active,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("spare_part", spare_part_id)
    return _to_response(dto)
