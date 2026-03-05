"""Purchase request API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_approval_use_case,
    get_create_purchase_request_line_use_case,
    get_create_purchase_request_use_case,
    get_list_approvals_use_case,
    get_list_purchase_request_lines_use_case,
    get_list_purchase_requests_use_case,
    get_purchase_request_line_repository,
    get_purchase_request_repository,
    get_update_purchase_request_line_use_case,
    get_update_purchase_request_status_use_case,
)
from app.application.dtos.purchase_request import (
    ApprovalCreate as ApprovalCreateDTO,
    PurchaseRequestCreate as CreateDTO,
    PurchaseRequestLineCreate as LineCreateDTO,
    PurchaseRequestLineUpdate as LineUpdateDTO,
    PurchaseRequestResult,
)
from app.application.use_cases.approval import CreateApprovalUseCase, ListApprovalsUseCase
from app.application.use_cases.purchase_request import (
    CreatePurchaseRequestUseCase,
    ListPurchaseRequestsUseCase,
    UpdatePurchaseRequestStatusUseCase,
)
from app.application.use_cases.purchase_request_line import (
    CreatePurchaseRequestLineUseCase,
    ListPurchaseRequestLinesUseCase,
    UpdatePurchaseRequestLineUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.purchase_request_line_repo import (
    PurchaseRequestLineRepository,
)
from app.infrastructure.persistence.repositories.purchase_request_repo import (
    PurchaseRequestRepository,
)
from app.schemas.purchase_request import (
    ApprovalCreate,
    ApprovalResponse,
    PurchaseRequestCreate,
    PurchaseRequestLineCreate,
    PurchaseRequestLineResponse,
    PurchaseRequestLineUpdate,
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


# ----- Lines -----


def _line_to_response(dto):
    return PurchaseRequestLineResponse(
        id=dto.id,
        purchase_request_id=dto.purchase_request_id,
        line_number=dto.line_number,
        description=dto.description,
        quantity=dto.quantity,
        unit_of_measure=dto.unit_of_measure,
        estimated_unit_price=dto.estimated_unit_price,
        estimated_total_amount=dto.estimated_total_amount,
        currency=dto.currency,
        asset_category_id=dto.asset_category_id,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get(
    "/{purchase_request_id}/lines",
    response_model=list[PurchaseRequestLineResponse],
)
async def list_purchase_request_lines(
    purchase_request_id: str,
    use_case: Annotated[
        ListPurchaseRequestLinesUseCase,
        Depends(get_list_purchase_request_lines_use_case),
    ],
) -> list[PurchaseRequestLineResponse]:
    """List all lines for a purchase request."""
    dtos = await use_case.execute(purchase_request_id)
    return [_line_to_response(d) for d in dtos]


@router.post(
    "/{purchase_request_id}/lines",
    response_model=PurchaseRequestLineResponse,
    status_code=201,
)
async def create_purchase_request_line(
    purchase_request_id: str,
    body: PurchaseRequestLineCreate,
    use_case: Annotated[
        CreatePurchaseRequestLineUseCase,
        Depends(get_create_purchase_request_line_use_case),
    ],
) -> PurchaseRequestLineResponse:
    """Add a line to a purchase request."""
    dto = await use_case.execute(
        LineCreateDTO(
            purchase_request_id=purchase_request_id,
            line_number=body.line_number,
            description=body.description,
            quantity=body.quantity,
            unit_of_measure=body.unit_of_measure,
            estimated_unit_price=body.estimated_unit_price,
            estimated_total_amount=body.estimated_total_amount,
            currency=body.currency,
            asset_category_id=body.asset_category_id,
            notes=body.notes,
        )
    )
    return _line_to_response(dto)


@router.get(
    "/{purchase_request_id}/lines/{line_id}",
    response_model=PurchaseRequestLineResponse,
)
async def get_purchase_request_line(
    purchase_request_id: str,
    line_id: str,
    repo: Annotated[
        PurchaseRequestLineRepository,
        Depends(get_purchase_request_line_repository),
    ],
) -> PurchaseRequestLineResponse:
    """Get a purchase request line by id."""
    dto = await repo.get_by_id(line_id)
    if dto is None or dto.purchase_request_id != purchase_request_id:
        raise ResourceNotFoundException("purchase_request_line", line_id)
    return _line_to_response(dto)


@router.patch(
    "/{purchase_request_id}/lines/{line_id}",
    response_model=PurchaseRequestLineResponse,
)
async def update_purchase_request_line(
    purchase_request_id: str,
    line_id: str,
    body: PurchaseRequestLineUpdate,
    use_case: Annotated[
        UpdatePurchaseRequestLineUseCase,
        Depends(get_update_purchase_request_line_use_case),
    ],
    repo: Annotated[
        PurchaseRequestLineRepository,
        Depends(get_purchase_request_line_repository),
    ],
) -> PurchaseRequestLineResponse:
    """Update a purchase request line."""
    existing = await repo.get_by_id(line_id)
    if existing is None or existing.purchase_request_id != purchase_request_id:
        raise ResourceNotFoundException("purchase_request_line", line_id)
    dto = await use_case.execute(
        line_id,
        LineUpdateDTO(
            line_number=body.line_number,
            description=body.description,
            quantity=body.quantity,
            unit_of_measure=body.unit_of_measure,
            estimated_unit_price=body.estimated_unit_price,
            estimated_total_amount=body.estimated_total_amount,
            currency=body.currency,
            asset_category_id=body.asset_category_id,
            notes=body.notes,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("purchase_request_line", line_id)
    return _line_to_response(dto)


# ----- Approvals -----


def _approval_to_response(dto):
    return ApprovalResponse(
        id=dto.id,
        approvable_type=dto.approvable_type,
        approvable_id=dto.approvable_id,
        approval_level=dto.approval_level,
        status=dto.status,
        approver_user_id=dto.approver_user_id,
        due_at=dto.due_at,
        decided_at=dto.decided_at,
        decision_notes=dto.decision_notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get(
    "/{purchase_request_id}/approvals",
    response_model=list[ApprovalResponse],
)
async def list_purchase_request_approvals(
    purchase_request_id: str,
    use_case: Annotated[
        ListApprovalsUseCase,
        Depends(get_list_approvals_use_case),
    ],
) -> list[ApprovalResponse]:
    """List all approvals for this purchase request."""
    dtos = await use_case.execute(
        approvable_type="PurchaseRequest",
        approvable_id=purchase_request_id,
    )
    return [_approval_to_response(d) for d in dtos]


@router.post(
    "/{purchase_request_id}/approvals",
    response_model=ApprovalResponse,
    status_code=201,
)
async def create_purchase_request_approval(
    purchase_request_id: str,
    body: ApprovalCreate,
    use_case: Annotated[
        CreateApprovalUseCase,
        Depends(get_create_approval_use_case),
    ],
) -> ApprovalResponse:
    """Create an approval step for this purchase request."""
    dto = await use_case.execute(
        ApprovalCreateDTO(
            approvable_type="PurchaseRequest",
            approvable_id=purchase_request_id,
            approval_level=body.approval_level,
            status=body.status,
            approver_user_id=body.approver_user_id,
            due_at=body.due_at,
            decision_notes=body.decision_notes,
        )
    )
    return _approval_to_response(dto)
