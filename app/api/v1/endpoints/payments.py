"""Payment API: thin routes delegating to use cases."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_payment_use_case,
    get_list_payments_by_invoice_use_case,
    get_payment_repository,
)
from app.application.dtos.payment import PaymentCreate as CreateDTO, PaymentResult
from app.application.use_cases.payment import (
    CreatePaymentUseCase,
    ListPaymentsByInvoiceUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.payment_repo import PaymentRepository
from app.schemas.payment import PaymentCreate, PaymentResponse

router = APIRouter()


def _to_response(dto: PaymentResult) -> PaymentResponse:
    """Map DTO to response schema."""
    return PaymentResponse(
        id=dto.id,
        invoice_id=dto.invoice_id,
        amount_minor=dto.amount_minor,
        currency=dto.currency,
        status=dto.status,
        paid_at=dto.paid_at,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[PaymentResponse])
async def list_payments(
    invoice_id: str,
    use_case: Annotated[
        ListPaymentsByInvoiceUseCase,
        Depends(get_list_payments_by_invoice_use_case),
    ],
) -> list[PaymentResponse]:
    """List payments for an invoice (query param invoice_id)."""
    dtos = await use_case.execute(invoice_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=PaymentResponse, status_code=201)
async def create_payment(
    body: PaymentCreate,
    use_case: Annotated[
        CreatePaymentUseCase,
        Depends(get_create_payment_use_case),
    ],
) -> PaymentResponse:
    """Create a payment (total payments cannot exceed invoice amount)."""
    dto = await use_case.execute(
        CreateDTO(
            invoice_id=body.invoice_id,
            amount_minor=body.amount_minor,
            currency=body.currency,
        )
    )
    return _to_response(dto)


@router.get("/{payment_id}", response_model=PaymentResponse)
async def get_payment(
    payment_id: str,
    repo: Annotated[PaymentRepository, Depends(get_payment_repository)],
) -> PaymentResponse:
    """Get a payment by id."""
    dto = await repo.get_by_id(payment_id)
    if dto is None:
        raise ResourceNotFoundException("payment", payment_id)
    return _to_response(dto)
