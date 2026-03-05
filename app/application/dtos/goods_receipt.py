"""DTOs for goods receipt use cases."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class GoodsReceiptLineResult:
    id: str
    goods_receipt_id: str
    purchase_order_line_id: str
    quantity_received: Decimal
    created_at: datetime


@dataclass(frozen=True)
class GoodsReceiptResult:
    id: str
    receipt_number: str
    purchase_order_id: str
    received_at: datetime
    received_by_user_id: str | None
    branch_id: str | None
    notes: str | None
    created_at: datetime
    created_by: str | None


@dataclass(frozen=True)
class GoodsReceiptLineCreate:
    purchase_order_line_id: str
    quantity_received: Decimal


@dataclass(frozen=True)
class GoodsReceiptCreate:
    receipt_number: str
    purchase_order_id: str
    received_at: datetime | None = None
    received_by_user_id: str | None = None
    branch_id: str | None = None
    notes: str | None = None
    created_by: str | None = None
    lines: list[GoodsReceiptLineCreate] | None = None
