"""Purchase order API."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_goods_receipt_use_case,
    get_create_purchase_order_line_use_case,
    get_create_purchase_order_use_case,
    get_list_goods_receipts_use_case,
    get_list_purchase_order_lines_use_case,
    get_list_purchase_orders_use_case,
    get_purchase_order_repository,
    get_update_purchase_order_line_use_case,
    get_update_purchase_order_use_case,
)
from app.application.dtos.purchase_order import (
    PurchaseOrderCreate as PurchaseOrderCreateDTO,
    PurchaseOrderLineCreate as PurchaseOrderLineCreateDTO,
    PurchaseOrderLineUpdate as PurchaseOrderLineUpdateDTO,
    PurchaseOrderUpdate as PurchaseOrderUpdateDTO,
)
from app.application.dtos.goods_receipt import (
    GoodsReceiptCreate as GoodsReceiptCreateDTO,
    GoodsReceiptLineCreate as GoodsReceiptLineCreateDTO,
)
from app.application.use_cases.goods_receipt import (
    CreateGoodsReceiptUseCase,
    ListGoodsReceiptsUseCase,
)
from app.application.use_cases.purchase_order import (
    CreatePurchaseOrderLineUseCase,
    CreatePurchaseOrderUseCase,
    ListPurchaseOrderLinesUseCase,
    ListPurchaseOrdersUseCase,
    UpdatePurchaseOrderLineUseCase,
    UpdatePurchaseOrderUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.purchase_order_repo import (
    PurchaseOrderRepository,
)
from app.schemas.goods_receipt import GoodsReceiptCreate, GoodsReceiptResponse
from app.schemas.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderLineCreate,
    PurchaseOrderLineResponse,
    PurchaseOrderLineUpdate,
    PurchaseOrderResponse,
    PurchaseOrderUpdate,
)

router = APIRouter()


def _po_to_response(dto):
    return PurchaseOrderResponse(
        id=dto.id,
        po_number=dto.po_number,
        purchase_request_id=dto.purchase_request_id,
        vendor_id=dto.vendor_id,
        status=dto.status,
        order_date=dto.order_date,
        requested_delivery_date=dto.requested_delivery_date,
        branch_id=dto.branch_id,
        cost_center_id=dto.cost_center_id,
        total_amount=dto.total_amount,
        currency=dto.currency,
        sent_to_vendor_at=dto.sent_to_vendor_at,
        acknowledged_at=dto.acknowledged_at,
        closed_at=dto.closed_at,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def _line_to_response(dto):
    return PurchaseOrderLineResponse(
        id=dto.id,
        purchase_order_id=dto.purchase_order_id,
        line_number=dto.line_number,
        purchase_request_line_id=dto.purchase_request_line_id,
        description=dto.description,
        quantity_ordered=dto.quantity_ordered,
        quantity_received=dto.quantity_received,
        quantity_invoiced=dto.quantity_invoiced,
        unit_price=dto.unit_price,
        total_amount=dto.total_amount,
        currency=dto.currency,
        asset_category_id=dto.asset_category_id,
        asset_id=dto.asset_id,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[PurchaseOrderResponse])
async def list_purchase_orders(
    use_case: Annotated[
        ListPurchaseOrdersUseCase, Depends(get_list_purchase_orders_use_case)
    ],
    purchase_request_id: str | None = Query(None),
    vendor_id: str | None = Query(None),
):
    dtos = await use_case.execute(
        purchase_request_id=purchase_request_id,
        vendor_id=vendor_id,
    )
    return [_po_to_response(d) for d in dtos]


@router.post("", response_model=PurchaseOrderResponse, status_code=201)
async def create_purchase_order(
    body: PurchaseOrderCreate,
    use_case: Annotated[
        CreatePurchaseOrderUseCase, Depends(get_create_purchase_order_use_case)
    ],
):
    dto = await use_case.execute(
        PurchaseOrderCreateDTO(
            po_number=body.po_number,
            vendor_id=body.vendor_id,
            order_date=body.order_date,
            purchase_request_id=body.purchase_request_id,
            status=body.status,
            requested_delivery_date=body.requested_delivery_date,
            branch_id=body.branch_id,
            cost_center_id=body.cost_center_id,
            total_amount=body.total_amount,
            currency=body.currency,
            notes=body.notes,
        )
    )
    return _po_to_response(dto)


@router.get("/{purchase_order_id}", response_model=PurchaseOrderResponse)
async def get_purchase_order(
    purchase_order_id: str,
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
):
    dto = await repo.get_by_id(purchase_order_id)
    if dto is None:
        raise ResourceNotFoundException("purchase_order", purchase_order_id)
    return _po_to_response(dto)


@router.patch("/{purchase_order_id}", response_model=PurchaseOrderResponse)
async def update_purchase_order(
    purchase_order_id: str,
    body: PurchaseOrderUpdate,
    use_case: Annotated[
        UpdatePurchaseOrderUseCase, Depends(get_update_purchase_order_use_case)
    ],
):
    dto = await use_case.execute(
        purchase_order_id,
        PurchaseOrderUpdateDTO(
            status=body.status,
            requested_delivery_date=body.requested_delivery_date,
            branch_id=body.branch_id,
            cost_center_id=body.cost_center_id,
            total_amount=body.total_amount,
            notes=body.notes,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("purchase_order", purchase_order_id)
    return _po_to_response(dto)


@router.get(
    "/{purchase_order_id}/lines",
    response_model=list[PurchaseOrderLineResponse],
)
async def list_purchase_order_lines(
    purchase_order_id: str,
    use_case: Annotated[
        ListPurchaseOrderLinesUseCase, Depends(get_list_purchase_order_lines_use_case)
    ],
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
):
    _ = await repo.get_by_id(purchase_order_id)
    if _ is None:
        raise ResourceNotFoundException("purchase_order", purchase_order_id)
    dtos = await use_case.execute(purchase_order_id)
    return [_line_to_response(d) for d in dtos]


@router.post(
    "/{purchase_order_id}/lines",
    response_model=PurchaseOrderLineResponse,
    status_code=201,
)
async def create_purchase_order_line(
    purchase_order_id: str,
    body: PurchaseOrderLineCreate,
    use_case: Annotated[
        CreatePurchaseOrderLineUseCase, Depends(get_create_purchase_order_line_use_case)
    ],
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
):
    _ = await repo.get_by_id(purchase_order_id)
    if _ is None:
        raise ResourceNotFoundException("purchase_order", purchase_order_id)
    dto = await use_case.execute(
        purchase_order_id,
        PurchaseOrderLineCreateDTO(
            line_number=body.line_number,
            purchase_request_line_id=body.purchase_request_line_id,
            description=body.description,
            quantity_ordered=body.quantity_ordered,
            unit_price=body.unit_price,
            total_amount=body.total_amount,
            currency=body.currency,
            asset_category_id=body.asset_category_id,
            asset_id=body.asset_id,
        ),
    )
    return _line_to_response(dto)


@router.get(
    "/{purchase_order_id}/lines/{line_id}",
    response_model=PurchaseOrderLineResponse,
)
async def get_purchase_order_line(
    purchase_order_id: str,
    line_id: str,
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
):
    po = await repo.get_by_id(purchase_order_id)
    if po is None:
        raise ResourceNotFoundException("purchase_order", purchase_order_id)
    dto = await repo.get_line_by_id(line_id)
    if dto is None or dto.purchase_order_id != purchase_order_id:
        raise ResourceNotFoundException("purchase_order_line", line_id)
    return _line_to_response(dto)


@router.patch(
    "/{purchase_order_id}/lines/{line_id}",
    response_model=PurchaseOrderLineResponse,
)
async def update_purchase_order_line(
    purchase_order_id: str,
    line_id: str,
    body: PurchaseOrderLineUpdate,
    use_case: Annotated[
        UpdatePurchaseOrderLineUseCase, Depends(get_update_purchase_order_line_use_case)
    ],
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
):
    po = await repo.get_by_id(purchase_order_id)
    if po is None:
        raise ResourceNotFoundException("purchase_order", purchase_order_id)
    dto = await repo.get_line_by_id(line_id)
    if dto is None or dto.purchase_order_id != purchase_order_id:
        raise ResourceNotFoundException("purchase_order_line", line_id)
    updated = await use_case.execute(
        line_id,
        PurchaseOrderLineUpdateDTO(
            quantity_received=body.quantity_received,
            quantity_invoiced=body.quantity_invoiced,
            unit_price=body.unit_price,
            total_amount=body.total_amount,
            asset_id=body.asset_id,
        ),
    )
    if updated is None:
        raise ResourceNotFoundException("purchase_order_line", line_id)
    return _line_to_response(updated)


# ----- Goods receipts -----


def _goods_receipt_to_response(dto):
    return GoodsReceiptResponse(
        id=dto.id,
        receipt_number=dto.receipt_number,
        purchase_order_id=dto.purchase_order_id,
        received_at=dto.received_at,
        received_by_user_id=dto.received_by_user_id,
        branch_id=dto.branch_id,
        notes=dto.notes,
        created_at=dto.created_at,
        created_by=dto.created_by,
    )


@router.get(
    "/{purchase_order_id}/goods-receipts",
    response_model=list[GoodsReceiptResponse],
)
async def list_goods_receipts(
    purchase_order_id: str,
    use_case: Annotated[
        ListGoodsReceiptsUseCase, Depends(get_list_goods_receipts_use_case)
    ],
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
):
    _ = await repo.get_by_id(purchase_order_id)
    if _ is None:
        raise ResourceNotFoundException("purchase_order", purchase_order_id)
    dtos = await use_case.execute(purchase_order_id)
    return [_goods_receipt_to_response(d) for d in dtos]


@router.post(
    "/{purchase_order_id}/goods-receipts",
    response_model=GoodsReceiptResponse,
    status_code=201,
)
async def create_goods_receipt(
    purchase_order_id: str,
    body: GoodsReceiptCreate,
    use_case: Annotated[
        CreateGoodsReceiptUseCase, Depends(get_create_goods_receipt_use_case)
    ],
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
):
    _ = await repo.get_by_id(purchase_order_id)
    if _ is None:
        raise ResourceNotFoundException("purchase_order", purchase_order_id)
    dto = await use_case.execute(
        GoodsReceiptCreateDTO(
            receipt_number=body.receipt_number,
            purchase_order_id=purchase_order_id,
            received_at=body.received_at,
            received_by_user_id=body.received_by_user_id,
            branch_id=body.branch_id,
            notes=body.notes,
            lines=[
                GoodsReceiptLineCreateDTO(
                    purchase_order_line_id=line.purchase_order_line_id,
                    quantity_received=line.quantity_received,
                )
                for line in body.lines
            ],
        )
    )
    return _goods_receipt_to_response(dto)
