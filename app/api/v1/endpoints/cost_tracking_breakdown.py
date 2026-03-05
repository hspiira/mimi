"""Cost tracking breakdown API (cost breakdown by asset or PO line)."""

from decimal import Decimal
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_cost_tracking_breakdown_use_case,
    get_list_cost_tracking_breakdown_use_case,
)
from app.application.dtos.budget import (
    CostTrackingBreakdownCreate as CostTrackingBreakdownCreateDTO,
)
from app.application.use_cases.budget import (
    CreateCostTrackingBreakdownUseCase,
    ListCostTrackingBreakdownUseCase,
)
from app.schemas.budget import (
    CostTrackingBreakdownCreate,
    CostTrackingBreakdownResponse,
)

router = APIRouter()


def _to_response(dto) -> CostTrackingBreakdownResponse:
    return CostTrackingBreakdownResponse(
        id=dto.id,
        asset_id=dto.asset_id,
        purchase_order_line_id=dto.purchase_order_line_id,
        cost_type=dto.cost_type,
        amount=float(dto.amount),
        currency=dto.currency,
        created_at=dto.created_at,
        created_by=dto.created_by,
    )


@router.get("", response_model=list[CostTrackingBreakdownResponse])
async def list_cost_tracking_breakdown(
    use_case: Annotated[
        ListCostTrackingBreakdownUseCase,
        Depends(get_list_cost_tracking_breakdown_use_case),
    ],
    asset_id: str | None = Query(None),
    purchase_order_line_id: str | None = Query(None),
) -> list[CostTrackingBreakdownResponse]:
    """List cost breakdown by asset or by purchase order line (one of the two required)."""
    dtos = await use_case.execute(
        asset_id=asset_id,
        purchase_order_line_id=purchase_order_line_id,
    )
    return [_to_response(d) for d in dtos]


@router.post("", response_model=CostTrackingBreakdownResponse, status_code=201)
async def create_cost_tracking_breakdown(
    body: CostTrackingBreakdownCreate,
    use_case: Annotated[
        CreateCostTrackingBreakdownUseCase,
        Depends(get_create_cost_tracking_breakdown_use_case),
    ],
) -> CostTrackingBreakdownResponse:
    """Create a cost breakdown line (asset or PO line: purchase, freight, tax, etc.)."""
    dto = await use_case.execute(
        CostTrackingBreakdownCreateDTO(
            asset_id=body.asset_id,
            purchase_order_line_id=body.purchase_order_line_id,
            cost_type=body.cost_type,
            amount=Decimal(str(body.amount)),
            currency=body.currency,
        )
    )
    return _to_response(dto)
