"""LPO API: thin routes delegating to use cases."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_issue_lpo_use_case,
    get_list_lpos_use_case,
    get_lpo_repository,
)
from app.application.dtos.lpo import LpoResult
from app.application.use_cases.lpo import IssueLpoUseCase, ListLposUseCase
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.lpo_repo import LpoRepository
from app.schemas.lpo import IssueLpoRequest, LpoResponse

router = APIRouter()


def _to_response(dto: LpoResult) -> LpoResponse:
    """Map DTO to response schema."""
    return LpoResponse(
        id=dto.id,
        lpo_number=dto.lpo_number,
        quotation_id=dto.quotation_id,
        purchase_request_id=dto.purchase_request_id,
        supplier_id=dto.supplier_id,
        amount_minor=dto.amount_minor,
        currency=dto.currency,
        status=dto.status,
        issued_at=dto.issued_at,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[LpoResponse])
async def list_lpos(
    use_case: Annotated[ListLposUseCase, Depends(get_list_lpos_use_case)],
) -> list[LpoResponse]:
    """List all LPOs."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=LpoResponse, status_code=201)
async def issue_lpo(
    body: IssueLpoRequest,
    use_case: Annotated[IssueLpoUseCase, Depends(get_issue_lpo_use_case)],
) -> LpoResponse:
    """Issue an LPO from an accepted quotation (purchase request must be approved)."""
    dto = await use_case.execute(body.quotation_id)
    return _to_response(dto)


@router.get("/{lpo_id}", response_model=LpoResponse)
async def get_lpo(
    lpo_id: str,
    repo: Annotated[LpoRepository, Depends(get_lpo_repository)],
) -> LpoResponse:
    """Get an LPO by id."""
    dto = await repo.get_by_id(lpo_id)
    if dto is None:
        raise ResourceNotFoundException("lpo", lpo_id)
    return _to_response(dto)
