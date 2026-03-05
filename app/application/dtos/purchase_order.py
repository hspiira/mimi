"""DTOs for purchase order use cases."""

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass(frozen=True)
class PurchaseOrderLineResult:
    id: str
    purchase_order_id: str
    line_number: int
    purchase_request_line_id: str | None
    description: str
    quantity_ordered: Decimal
    quantity_received: Decimal
    quantity_invoiced: Decimal
    unit_price: Decimal | None
    total_amount: Decimal | None
    currency: str | None
    asset_category_id: str | None
    asset_id: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class PurchaseOrderLineCreate:
    line_number: int
    description: str
    quantity_ordered: Decimal
    purchase_request_line_id: str | None = None
    unit_price: Decimal | None = None
    total_amount: Decimal | None = None
    currency: str | None = None
    asset_category_id: str | None = None
    asset_id: str | None = None


@dataclass(frozen=True)
class PurchaseOrderLineUpdate:
    quantity_received: Decimal | None = None
    quantity_invoiced: Decimal | None = None
    unit_price: Decimal | None = None
    total_amount: Decimal | None = None
    asset_id: str | None = None


@dataclass(frozen=True)
class PurchaseOrderResult:
    id: str
    po_number: str
    purchase_request_id: str | None
    vendor_id: str
    status: str
    order_date: date
    requested_delivery_date: date | None
    branch_id: str | None
    cost_center_id: str | None
    total_amount: Decimal | None
    currency: str
    sent_to_vendor_at: datetime | None
    acknowledged_at: datetime | None
    closed_at: datetime | None
    notes: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class PurchaseOrderCreate:
    po_number: str
    vendor_id: str
    order_date: date
    purchase_request_id: str | None = None
    status: str = "DRAFT"
    requested_delivery_date: date | None = None
    branch_id: str | None = None
    cost_center_id: str | None = None
    total_amount: Decimal | None = None
    currency: str = "USD"
    notes: str | None = None
    created_by: str | None = None
    updated_by: str | None = None


@dataclass(frozen=True)
class PurchaseOrderUpdate:
    status: str | None = None
    requested_delivery_date: date | None = None
    branch_id: str | None = None
    cost_center_id: str | None = None
    total_amount: Decimal | None = None
    sent_to_vendor_at: datetime | None = None
    acknowledged_at: datetime | None = None
    closed_at: datetime | None = None
    notes: str | None = None
    updated_by: str | None = None
