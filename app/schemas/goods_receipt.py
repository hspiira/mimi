"""Request/response schemas for goods receipt API."""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class GoodsReceiptLineCreate(BaseModel):
    purchase_order_line_id: str
    quantity_received: Decimal = Field(..., gt=0)


class GoodsReceiptCreate(BaseModel):
    receipt_number: str = Field(..., min_length=1, max_length=64)
    received_at: datetime | None = None
    received_by_user_id: str | None = None
    branch_id: str | None = None
    notes: str | None = None
    lines: list[GoodsReceiptLineCreate] = Field(..., min_length=1)


class GoodsReceiptLineResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    goods_receipt_id: str
    purchase_order_line_id: str
    quantity_received: Decimal
    created_at: datetime


class GoodsReceiptResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    receipt_number: str
    purchase_order_id: str
    received_at: datetime
    received_by_user_id: str | None
    branch_id: str | None
    notes: str | None
    created_at: datetime
    created_by: str | None
