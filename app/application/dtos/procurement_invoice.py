"""DTOs for procurement invoice use cases."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass(frozen=True)
class ProcurementInvoiceLineResult:
    id: str
    invoice_id: str
    purchase_order_line_id: str
    line_number: int
    quantity: Decimal
    unit_price: Decimal | None
    total_amount: Decimal | None
    created_at: datetime


@dataclass(frozen=True)
class ProcurementInvoiceLineCreate:
    purchase_order_line_id: str
    line_number: int
    quantity: Decimal
    unit_price: Decimal | None = None
    total_amount: Decimal | None = None


@dataclass(frozen=True)
class ProcurementInvoiceResult:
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


@dataclass(frozen=True)
class ProcurementInvoiceCreate:
    invoice_number: str
    purchase_order_id: str
    vendor_id: str
    invoice_date: date
    total_amount: Decimal
    currency: str
    vendor_invoice_number: str | None = None
    due_date: date | None = None
    tax_amount: Decimal | None = None
    status: str = "DRAFT"
    notes: str | None = None
    created_by: str | None = None
    updated_by: str | None = None
    lines: list[ProcurementInvoiceLineCreate] | None = None


@dataclass(frozen=True)
class ProcurementInvoiceUpdate:
    status: str | None = None
    paid_amount: Decimal | None = None
    notes: str | None = None
    updated_by: str | None = None


@dataclass(frozen=True)
class ProcurementPaymentResult:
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


@dataclass(frozen=True)
class ProcurementPaymentCreate:
    payment_reference: str
    procurement_invoice_id: str
    amount: Decimal
    currency: str
    payment_date: date
    payment_method: str | None = None
    bank_reference: str | None = None
    notes: str | None = None
    created_by: str | None = None
