"""Branch API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_branch_repository,
    get_create_branch_use_case,
    get_list_branches_use_case,
    get_update_branch_use_case,
)
from app.application.dtos.branch import (
    BranchCreate as BranchCreateDTO,
    BranchUpdate as BranchUpdateDTO,
)
from app.application.use_cases.branch import (
    CreateBranchUseCase,
    ListBranchesUseCase,
    UpdateBranchUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.branch_repo import BranchRepository
from app.schemas.branch import BranchCreate, BranchResponse, BranchUpdate

router = APIRouter()


def _to_response(dto):  # BranchResult
    return BranchResponse(
        id=dto.id,
        code=dto.code,
        name=dto.name,
        short_name=dto.short_name,
        address_line_1=dto.address_line_1,
        address_line_2=dto.address_line_2,
        city=dto.city,
        state_region=dto.state_region,
        postal_code=dto.postal_code,
        country_iso=dto.country_iso,
        timezone=dto.timezone,
        is_active=dto.is_active,
        cost_center_code=dto.cost_center_code,
        gl_location_code=dto.gl_location_code,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[BranchResponse])
async def list_branches(
    use_case: Annotated[ListBranchesUseCase, Depends(get_list_branches_use_case)],
) -> list[BranchResponse]:
    """List all branches."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=BranchResponse, status_code=201)
async def create_branch(
    body: BranchCreate,
    use_case: Annotated[CreateBranchUseCase, Depends(get_create_branch_use_case)],
) -> BranchResponse:
    """Create a branch. Code and name required."""
    dto = await use_case.execute(
        BranchCreateDTO(
            code=body.code,
            name=body.name,
            short_name=body.short_name,
            address_line_1=body.address_line_1,
            address_line_2=body.address_line_2,
            city=body.city,
            state_region=body.state_region,
            postal_code=body.postal_code,
            country_iso=body.country_iso,
            timezone=body.timezone,
            is_active=body.is_active,
            cost_center_code=body.cost_center_code,
            gl_location_code=body.gl_location_code,
        )
    )
    return _to_response(dto)


@router.get("/{branch_id}", response_model=BranchResponse)
async def get_branch(
    branch_id: str,
    repo: Annotated[BranchRepository, Depends(get_branch_repository)],
) -> BranchResponse:
    """Get a branch by id."""
    dto = await repo.get_by_id(branch_id)
    if dto is None:
        raise ResourceNotFoundException("branch", branch_id)
    return _to_response(dto)


@router.patch("/{branch_id}", response_model=BranchResponse)
async def update_branch(
    branch_id: str,
    body: BranchUpdate,
    use_case: Annotated[UpdateBranchUseCase, Depends(get_update_branch_use_case)],
) -> BranchResponse:
    """Update a branch. Only provided fields are updated."""
    dto = await use_case.execute(
        branch_id,
        BranchUpdateDTO(
            code=body.code,
            name=body.name,
            short_name=body.short_name,
            address_line_1=body.address_line_1,
            address_line_2=body.address_line_2,
            city=body.city,
            state_region=body.state_region,
            postal_code=body.postal_code,
            country_iso=body.country_iso,
            timezone=body.timezone,
            is_active=body.is_active,
            cost_center_code=body.cost_center_code,
            gl_location_code=body.gl_location_code,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("branch", branch_id)
    return _to_response(dto)
