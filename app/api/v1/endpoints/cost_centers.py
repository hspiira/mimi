"""Cost center API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_cost_center_repository,
    get_create_cost_center_use_case,
    get_list_cost_centers_use_case,
    get_update_cost_center_use_case,
)
from app.application.dtos.cost_center import (
    CostCenterCreate as CostCenterCreateDTO,
    CostCenterUpdate as CostCenterUpdateDTO,
)
from app.application.use_cases.cost_center import (
    CreateCostCenterUseCase,
    ListCostCentersUseCase,
    UpdateCostCenterUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.cost_center_repo import (
    CostCenterRepository,
)
from app.schemas.cost_center import (
    CostCenterCreate,
    CostCenterResponse,
    CostCenterUpdate,
)

router = APIRouter()


def _to_response(dto):
    return CostCenterResponse(
        id=dto.id,
        code=dto.code,
        name=dto.name,
        description=dto.description,
        parent_id=dto.parent_id,
        branch_id=dto.branch_id,
        is_active=dto.is_active,
        gl_code=dto.gl_code,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[CostCenterResponse])
async def list_cost_centers(
    use_case: Annotated[
        ListCostCentersUseCase, Depends(get_list_cost_centers_use_case)
    ],
) -> list[CostCenterResponse]:
    """List all cost centers."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=CostCenterResponse, status_code=201)
async def create_cost_center(
    body: CostCenterCreate,
    use_case: Annotated[
        CreateCostCenterUseCase, Depends(get_create_cost_center_use_case)
    ],
) -> CostCenterResponse:
    """Create a cost center. Code and name required."""
    dto = await use_case.execute(
        CostCenterCreateDTO(
            code=body.code,
            name=body.name,
            description=body.description,
            parent_id=body.parent_id,
            branch_id=body.branch_id,
            is_active=body.is_active,
            gl_code=body.gl_code,
        )
    )
    return _to_response(dto)


@router.get("/{cost_center_id}", response_model=CostCenterResponse)
async def get_cost_center(
    cost_center_id: str,
    repo: Annotated[CostCenterRepository, Depends(get_cost_center_repository)],
) -> CostCenterResponse:
    """Get a cost center by id."""
    dto = await repo.get_by_id(cost_center_id)
    if dto is None:
        raise ResourceNotFoundException("cost_center", cost_center_id)
    return _to_response(dto)


@router.patch("/{cost_center_id}", response_model=CostCenterResponse)
async def update_cost_center(
    cost_center_id: str,
    body: CostCenterUpdate,
    use_case: Annotated[
        UpdateCostCenterUseCase, Depends(get_update_cost_center_use_case)
    ],
) -> CostCenterResponse:
    """Update a cost center. Only provided fields are updated."""
    dto = await use_case.execute(
        cost_center_id,
        CostCenterUpdateDTO(
            code=body.code,
            name=body.name,
            description=body.description,
            parent_id=body.parent_id,
            branch_id=body.branch_id,
            is_active=body.is_active,
            gl_code=body.gl_code,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("cost_center", cost_center_id)
    return _to_response(dto)
