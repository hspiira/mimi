"""Request/response schemas for procurement invoice API."""

from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProcurementInvoiceLineCreate(BaseModel):
    purchase_order_line_id: str
    line_number: int = Field(..., ge=0)
    quantity: Decimal = Field(..., gt=0)
    unit_price: Decimal | None = None
    total_amount: Decimal | None = None


class ProcurementInvoiceCreate(BaseModel):
    invoice_number: str = Field(..., min_length=1, max_length=64)
    purchase_order_id: str
    vendor_id: str
    invoice_date: date
    total_amount: Decimal = Field(..., gt=0)
    currency: str = Field(..., max_length=3)
    vendor_invoice_number: str | None = Field(None, max_length=128)
    due_date: date | None = None
    tax_amount: Decimal | None = None
    status: str = Field("DRAFT", max_length=32)
    notes: str | None = None
    lines: list[ProcurementInvoiceLineCreate] | None = None


class ProcurementInvoiceUpdate(BaseModel):
    status: str | None = None
    paid_amount: Decimal | None = Field(None, ge=0)
    notes: str | None = None


class ProcurementPaymentCreate(BaseModel):
    payment_reference: str = Field(..., min_length=1, max_length=128)
    amount: Decimal = Field(..., gt=0)
    currency: str = Field(..., max_length=3)
    payment_date: date
    payment_method: str | None = Field(None, max_length=32)
    bank_reference: str | None = Field(None, max_length=128)
    notes: str | None = None


class ProcurementPaymentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    payment_reference: str
    procurement_invoice_id: str
    amount: Decimal
    currency: str
    payment_date: date
    payment_method: str | None
    bank_reference: str | None
    notes: str | None
    created_at: datetime
    created_by: str | None


class ProcurementInvoiceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    invoice_number: str
    vendor_invoice_number: str | None
    purchase_order_id: str
    vendor_id: str
    invoice_date: date
    due_date: date | None
    total_amount: Decimal
    tax_amount: Decimal | None
    currency: str
    status: str
    paid_amount: Decimal
    notes: str | None
    created_at: datetime
    updated_at: datetime
