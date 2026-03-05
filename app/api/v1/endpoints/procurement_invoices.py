"""Procurement invoice API (PO-scoped vendor invoices)."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_procurement_invoice_use_case,
    get_create_procurement_payment_use_case,
    get_list_procurement_invoices_use_case,
    get_list_procurement_payments_use_case,
    get_procurement_invoice_repository,
    get_update_procurement_invoice_use_case,
)
from app.application.dtos.procurement_invoice import (
    ProcurementInvoiceCreate as ProcurementInvoiceCreateDTO,
    ProcurementInvoiceLineCreate as ProcurementInvoiceLineCreateDTO,
    ProcurementInvoiceUpdate as ProcurementInvoiceUpdateDTO,
    ProcurementPaymentCreate as ProcurementPaymentCreateDTO,
)
from app.application.use_cases.procurement_invoice import (
    CreateProcurementInvoiceUseCase,
    CreateProcurementPaymentUseCase,
    ListProcurementInvoicesUseCase,
    ListProcurementPaymentsUseCase,
    UpdateProcurementInvoiceUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.procurement_invoice_repo import (
    ProcurementInvoiceRepository,
)
from app.schemas.procurement_invoice import (
    ProcurementInvoiceCreate,
    ProcurementInvoiceResponse,
    ProcurementInvoiceUpdate,
    ProcurementPaymentCreate,
    ProcurementPaymentResponse,
)

router = APIRouter()


def _to_response(dto):
    return ProcurementInvoiceResponse(
        id=dto.id,
        invoice_number=dto.invoice_number,
        vendor_invoice_number=dto.vendor_invoice_number,
        purchase_order_id=dto.purchase_order_id,
        vendor_id=dto.vendor_id,
        invoice_date=dto.invoice_date,
        due_date=dto.due_date,
        total_amount=dto.total_amount,
        tax_amount=dto.tax_amount,
        currency=dto.currency,
        status=dto.status,
        paid_amount=dto.paid_amount,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[ProcurementInvoiceResponse])
async def list_procurement_invoices(
    use_case: Annotated[
        ListProcurementInvoicesUseCase, Depends(get_list_procurement_invoices_use_case)
    ],
    purchase_order_id: str = Query(..., description="Filter by purchase order"),
):
    dtos = await use_case.execute(purchase_order_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=ProcurementInvoiceResponse, status_code=201)
async def create_procurement_invoice(
    body: ProcurementInvoiceCreate,
    use_case: Annotated[
        CreateProcurementInvoiceUseCase, Depends(get_create_procurement_invoice_use_case)
    ],
):
    dto = await use_case.execute(
        ProcurementInvoiceCreateDTO(
            invoice_number=body.invoice_number,
            purchase_order_id=body.purchase_order_id,
            vendor_id=body.vendor_id,
            invoice_date=body.invoice_date,
            total_amount=body.total_amount,
            currency=body.currency,
            vendor_invoice_number=body.vendor_invoice_number,
            due_date=body.due_date,
            tax_amount=body.tax_amount,
            status=body.status,
            notes=body.notes,
            lines=[
                ProcurementInvoiceLineCreateDTO(
                    purchase_order_line_id=line.purchase_order_line_id,
                    line_number=line.line_number,
                    quantity=line.quantity,
                    unit_price=line.unit_price,
                    total_amount=line.total_amount,
                )
                for line in (body.lines or [])
            ],
        )
    )
    return _to_response(dto)


@router.get("/{invoice_id}", response_model=ProcurementInvoiceResponse)
async def get_procurement_invoice(
    invoice_id: str,
    repo: Annotated[
        ProcurementInvoiceRepository, Depends(get_procurement_invoice_repository)
    ],
):
    dto = await repo.get_by_id(invoice_id)
    if dto is None:
        raise ResourceNotFoundException("procurement_invoice", invoice_id)
    return _to_response(dto)


@router.patch("/{invoice_id}", response_model=ProcurementInvoiceResponse)
async def update_procurement_invoice(
    invoice_id: str,
    body: ProcurementInvoiceUpdate,
    use_case: Annotated[
        UpdateProcurementInvoiceUseCase, Depends(get_update_procurement_invoice_use_case)
    ],
):
    dto = await use_case.execute(
        invoice_id,
        ProcurementInvoiceUpdateDTO(
            status=body.status,
            paid_amount=body.paid_amount,
            notes=body.notes,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("procurement_invoice", invoice_id)
    return _to_response(dto)


# ----- Payments -----


def _payment_to_response(dto):
    return ProcurementPaymentResponse(
        id=dto.id,
        payment_reference=dto.payment_reference,
        procurement_invoice_id=dto.procurement_invoice_id,
        amount=dto.amount,
        currency=dto.currency,
        payment_date=dto.payment_date,
        payment_method=dto.payment_method,
        bank_reference=dto.bank_reference,
        notes=dto.notes,
        created_at=dto.created_at,
        created_by=dto.created_by,
    )


@router.get(
    "/{invoice_id}/payments",
    response_model=list[ProcurementPaymentResponse],
)
async def list_procurement_payments(
    invoice_id: str,
    use_case: Annotated[
        ListProcurementPaymentsUseCase, Depends(get_list_procurement_payments_use_case)
    ],
    repo: Annotated[
        ProcurementInvoiceRepository, Depends(get_procurement_invoice_repository)
    ],
):
    _ = await repo.get_by_id(invoice_id)
    if _ is None:
        raise ResourceNotFoundException("procurement_invoice", invoice_id)
    dtos = await use_case.execute(invoice_id)
    return [_payment_to_response(d) for d in dtos]


@router.post(
    "/{invoice_id}/payments",
    response_model=ProcurementPaymentResponse,
    status_code=201,
)
async def create_procurement_payment(
    invoice_id: str,
    body: ProcurementPaymentCreate,
    use_case: Annotated[
        CreateProcurementPaymentUseCase, Depends(get_create_procurement_payment_use_case)
    ],
    repo: Annotated[
        ProcurementInvoiceRepository, Depends(get_procurement_invoice_repository)
    ],
):
    _ = await repo.get_by_id(invoice_id)
    if _ is None:
        raise ResourceNotFoundException("procurement_invoice", invoice_id)
    dto = await use_case.execute(
        ProcurementPaymentCreateDTO(
            payment_reference=body.payment_reference,
            procurement_invoice_id=invoice_id,
            amount=body.amount,
            currency=body.currency,
            payment_date=body.payment_date,
            payment_method=body.payment_method,
            bank_reference=body.bank_reference,
            notes=body.notes,
        )
    )
    return _payment_to_response(dto)
