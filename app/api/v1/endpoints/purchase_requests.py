"""Purchase request API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_purchase_request_use_case,
    get_list_purchase_requests_use_case,
    get_purchase_request_repository,
    get_purchase_request_repository_transactional,
    get_update_purchase_request_status_use_case,
)
from app.application.dtos.purchase_request import (
    PurchaseRequestCreate as CreateDTO,
    PurchaseRequestResult,
)
from app.application.use_cases.purchase_request import (
    CreatePurchaseRequestUseCase,
    ListPurchaseRequestsUseCase,
    UpdatePurchaseRequestStatusUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.purchase_request_repo import (
    PurchaseRequestRepository,
)
from app.schemas.purchase_request import (
    PurchaseRequestCreate,
    PurchaseRequestResponse,
    PurchaseRequestUpdateStatus,
)

router = APIRouter()


def _to_response(dto: PurchaseRequestResult) -> PurchaseRequestResponse:
    """Map DTO to response schema."""
    return PurchaseRequestResponse(
        id=dto.id,
        status=dto.status,
        requester_ref=dto.requester_ref,
        description=dto.description,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[PurchaseRequestResponse])
async def list_purchase_requests(
    use_case: Annotated[
        ListPurchaseRequestsUseCase, Depends(get_list_purchase_requests_use_case)
    ],
) -> list[PurchaseRequestResponse]:
    """List all purchase requests."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=PurchaseRequestResponse, status_code=201)
async def create_purchase_request(
    body: PurchaseRequestCreate,
    use_case: Annotated[
        CreatePurchaseRequestUseCase, Depends(get_create_purchase_request_use_case)
    ],
) -> PurchaseRequestResponse:
    """Create a purchase request (status DRAFT)."""
    dto = await use_case.execute(
        CreateDTO(requester_ref=body.requester_ref, description=body.description)
    )
    return _to_response(dto)


@router.get("/{purchase_request_id}", response_model=PurchaseRequestResponse)
async def get_purchase_request(
    purchase_request_id: str,
    repo: Annotated[
        PurchaseRequestRepository, Depends(get_purchase_request_repository)
    ],
) -> PurchaseRequestResponse:
    """Get a purchase request by id."""
    dto = await repo.get_by_id(purchase_request_id)
    if dto is None:
        raise ResourceNotFoundException("purchase_request", purchase_request_id)
    return _to_response(dto)


@router.patch("/{purchase_request_id}/status", response_model=PurchaseRequestResponse)
async def update_purchase_request_status(
    purchase_request_id: str,
    body: PurchaseRequestUpdateStatus,
    use_case: Annotated[
        UpdatePurchaseRequestStatusUseCase,
        Depends(get_update_purchase_request_status_use_case),
    ],
) -> PurchaseRequestResponse:
    """Update purchase request status (validates allowed transitions)."""
    dto = await use_case.execute(purchase_request_id, body.status)
    if dto is None:
        raise ResourceNotFoundException("purchase_request", purchase_request_id)
    return _to_response(dto)
