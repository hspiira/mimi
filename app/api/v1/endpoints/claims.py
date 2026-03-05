"""Claim API: thin routes delegating to use cases."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_claim_repository,
    get_create_claim_use_case,
    get_list_claims_by_lpo_use_case,
)
from app.application.dtos.claim import ClaimCreate as CreateDTO, ClaimResult
from app.application.use_cases.claim import CreateClaimUseCase, ListClaimsByLpoUseCase
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.claim_repo import ClaimRepository
from app.schemas.claim import ClaimCreate, ClaimResponse

router = APIRouter()


def _to_response(dto: ClaimResult) -> ClaimResponse:
    return ClaimResponse(
        id=dto.id,
        lpo_id=dto.lpo_id,
        reference_number=dto.reference_number,
        description=dto.description,
        status=dto.status,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[ClaimResponse])
async def list_claims(
    lpo_id: str,
    use_case: Annotated[
        ListClaimsByLpoUseCase,
        Depends(get_list_claims_by_lpo_use_case),
    ],
) -> list[ClaimResponse]:
    """List claims for an LPO (query param lpo_id)."""
    dtos = await use_case.execute(lpo_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=ClaimResponse, status_code=201)
async def create_claim(
    body: ClaimCreate,
    use_case: Annotated[CreateClaimUseCase, Depends(get_create_claim_use_case)],
) -> ClaimResponse:
    """Create a claim linked to an LPO (e.g. insurance claim reference)."""
    dto = await use_case.execute(
        CreateDTO(
            lpo_id=body.lpo_id,
            reference_number=body.reference_number,
            description=body.description,
        )
    )
    return _to_response(dto)


@router.get("/{claim_id}", response_model=ClaimResponse)
async def get_claim(
    claim_id: str,
    repo: Annotated[ClaimRepository, Depends(get_claim_repository)],
) -> ClaimResponse:
    """Get a claim by id."""
    dto = await repo.get_by_id(claim_id)
    if dto is None:
        raise ResourceNotFoundException("claim", claim_id)
    return _to_response(dto)
