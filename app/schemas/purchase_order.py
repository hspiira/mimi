"""Request/response schemas for purchase order API."""

from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class PurchaseOrderLineCreate(BaseModel):
    line_number: int = Field(..., ge=0)
    purchase_request_line_id: str | None = None
    description: str = Field(..., max_length=500)
    quantity_ordered: Decimal = Field(..., gt=0)
    unit_price: Decimal | None = None
    total_amount: Decimal | None = None
    currency: str | None = Field(None, max_length=3)
    asset_category_id: str | None = None
    asset_id: str | None = None


class PurchaseOrderLineUpdate(BaseModel):
    quantity_received: Decimal | None = Field(None, ge=0)
    quantity_invoiced: Decimal | None = Field(None, ge=0)
    unit_price: Decimal | None = None
    total_amount: Decimal | None = None
    asset_id: str | None = None


class PurchaseOrderLineResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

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


class PurchaseOrderCreate(BaseModel):
    po_number: str = Field(..., min_length=1, max_length=64)
    vendor_id: str
    order_date: date
    purchase_request_id: str | None = None
    status: str = Field("DRAFT", max_length=32)
    requested_delivery_date: date | None = None
    branch_id: str | None = None
    cost_center_id: str | None = None
    total_amount: Decimal | None = None
    currency: str = Field("USD", max_length=3)
    notes: str | None = None


class PurchaseOrderUpdate(BaseModel):
    status: str | None = None
    requested_delivery_date: date | None = None
    branch_id: str | None = None
    cost_center_id: str | None = None
    total_amount: Decimal | None = None
    notes: str | None = None


class PurchaseOrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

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
