"""Quotation API: thin routes delegating to use cases."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_quotation_use_case,
    get_list_quotations_by_purchase_request_use_case,
    get_quotation_repository,
    get_quotation_repository_transactional,
    get_update_quotation_status_use_case,
)
from app.application.dtos.quotation import QuotationCreate as CreateDTO, QuotationResult
from app.application.use_cases.quotation import (
    CreateQuotationUseCase,
    ListQuotationsByPurchaseRequestUseCase,
    UpdateQuotationStatusUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.quotation_repo import QuotationRepository
from app.schemas.quotation import (
    QuotationCreate,
    QuotationResponse,
    QuotationUpdateStatus,
)

router = APIRouter()


def _to_response(dto: QuotationResult) -> QuotationResponse:
    """Map DTO to response schema."""
    return QuotationResponse(
        id=dto.id,
        purchase_request_id=dto.purchase_request_id,
        supplier_id=dto.supplier_id,
        amount_minor=dto.amount_minor,
        currency=dto.currency,
        status=dto.status,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[QuotationResponse])
async def list_quotations(
    purchase_request_id: str,
    use_case: Annotated[
        ListQuotationsByPurchaseRequestUseCase,
        Depends(get_list_quotations_by_purchase_request_use_case),
    ],
) -> list[QuotationResponse]:
    """List quotations for a purchase request (query param purchase_request_id)."""
    dtos = await use_case.execute(purchase_request_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=QuotationResponse, status_code=201)
async def create_quotation(
    body: QuotationCreate,
    use_case: Annotated[
        CreateQuotationUseCase, Depends(get_create_quotation_use_case)
    ],
) -> QuotationResponse:
    """Create a quotation for a purchase request (status PENDING)."""
    dto = await use_case.execute(
        CreateDTO(
            purchase_request_id=body.purchase_request_id,
            supplier_id=body.supplier_id,
            amount_minor=body.amount_minor,
            currency=body.currency,
        )
    )
    return _to_response(dto)


@router.get("/{quotation_id}", response_model=QuotationResponse)
async def get_quotation(
    quotation_id: str,
    repo: Annotated[
        QuotationRepository, Depends(get_quotation_repository)
    ],
) -> QuotationResponse:
    """Get a quotation by id."""
    dto = await repo.get_by_id(quotation_id)
    if dto is None:
        raise ResourceNotFoundException("quotation", quotation_id)
    return _to_response(dto)


@router.patch("/{quotation_id}/status", response_model=QuotationResponse)
async def update_quotation_status(
    quotation_id: str,
    body: QuotationUpdateStatus,
    use_case: Annotated[
        UpdateQuotationStatusUseCase,
        Depends(get_update_quotation_status_use_case),
    ],
) -> QuotationResponse:
    """Update quotation status (e.g. accept or reject)."""
    dto = await use_case.execute(quotation_id, body.status)
    if dto is None:
        raise ResourceNotFoundException("quotation", quotation_id)
    return _to_response(dto)
