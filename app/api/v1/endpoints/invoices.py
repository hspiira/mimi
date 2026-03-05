"""Invoice API: thin routes delegating to use cases."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_invoice_use_case,
    get_invoice_repository,
    get_list_invoices_by_lpo_use_case,
)
from app.application.dtos.invoice import InvoiceCreate as CreateDTO, InvoiceResult
from app.application.use_cases.invoice import (
    CreateInvoiceUseCase,
    ListInvoicesByLpoUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.invoice_repo import InvoiceRepository
from app.schemas.invoice import InvoiceCreate, InvoiceResponse

router = APIRouter()


def _to_response(dto: InvoiceResult) -> InvoiceResponse:
    """Map DTO to response schema."""
    return InvoiceResponse(
        id=dto.id,
        lpo_id=dto.lpo_id,
        amount_minor=dto.amount_minor,
        currency=dto.currency,
        status=dto.status,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[InvoiceResponse])
async def list_invoices(
    lpo_id: str,
    use_case: Annotated[
        ListInvoicesByLpoUseCase,
        Depends(get_list_invoices_by_lpo_use_case),
    ],
) -> list[InvoiceResponse]:
    """List invoices for an LPO (query param lpo_id)."""
    dtos = await use_case.execute(lpo_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=InvoiceResponse, status_code=201)
async def create_invoice(
    body: InvoiceCreate,
    use_case: Annotated[
        CreateInvoiceUseCase,
        Depends(get_create_invoice_use_case),
    ],
) -> InvoiceResponse:
    """Create an invoice (total invoiced cannot exceed total delivered for LPO)."""
    dto = await use_case.execute(
        CreateDTO(
            lpo_id=body.lpo_id,
            amount_minor=body.amount_minor,
            currency=body.currency,
        )
    )
    return _to_response(dto)


@router.get("/{invoice_id}", response_model=InvoiceResponse)
async def get_invoice(
    invoice_id: str,
    repo: Annotated[InvoiceRepository, Depends(get_invoice_repository)],
) -> InvoiceResponse:
    """Get an invoice by id."""
    dto = await repo.get_by_id(invoice_id)
    if dto is None:
        raise ResourceNotFoundException("invoice", invoice_id)
    return _to_response(dto)
