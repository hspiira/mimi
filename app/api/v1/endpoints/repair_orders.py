"""Repair order API."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_repair_order_use_case,
    get_create_repair_spare_part_usage_use_case,
    get_list_repair_order_status_history_use_case,
    get_list_repair_orders_use_case,
    get_list_repair_spare_part_usage_use_case,
    get_repair_order_repository,
    get_update_repair_order_use_case,
)
from app.application.dtos.repair_order import (
    RepairOrderCreate as RepairOrderCreateDTO,
    RepairOrderUpdate as RepairOrderUpdateDTO,
    RepairSparePartUsageCreate as RepairSparePartUsageCreateDTO,
)
from app.application.use_cases.repair_order import (
    CreateRepairOrderUseCase,
    CreateRepairSparePartUsageUseCase,
    ListRepairOrderStatusHistoryUseCase,
    ListRepairOrdersUseCase,
    ListRepairSparePartUsageUseCase,
    UpdateRepairOrderUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.repair_order_repo import (
    RepairOrderRepository,
)
from app.schemas.repair_order import (
    RepairOrderCreate,
    RepairOrderResponse,
    RepairOrderStatusHistoryResponse,
    RepairOrderUpdate,
    RepairSparePartUsageCreate,
    RepairSparePartUsageResponse,
)

router = APIRouter()


def _to_response(dto):
    return RepairOrderResponse(
        id=dto.id,
        repair_number=dto.repair_number,
        asset_id=dto.asset_id,
        fault_report_id=dto.fault_report_id,
        repair_type=dto.repair_type,
        status=dto.status,
        vendor_id=dto.vendor_id,
        vendor_reference=dto.vendor_reference,
        requested_at=dto.requested_at,
        approved_at=dto.approved_at,
        started_at=dto.started_at,
        completed_at=dto.completed_at,
        estimated_cost_amount=dto.estimated_cost_amount,
        estimated_cost_currency=dto.estimated_cost_currency,
        actual_cost_amount=dto.actual_cost_amount,
        actual_cost_currency=dto.actual_cost_currency,
        branch_id=dto.branch_id,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def _status_to_response(dto):
    return RepairOrderStatusHistoryResponse(
        id=dto.id,
        repair_order_id=dto.repair_order_id,
        from_status=dto.from_status,
        to_status=dto.to_status,
        effective_at=dto.effective_at,
        changed_by=dto.changed_by,
        notes=dto.notes,
        created_at=dto.created_at,
    )


def _usage_to_response(dto):
    return RepairSparePartUsageResponse(
        id=dto.id,
        repair_order_id=dto.repair_order_id,
        spare_part_id=dto.spare_part_id,
        quantity=dto.quantity,
        unit_cost_amount=dto.unit_cost_amount,
        unit_cost_currency=dto.unit_cost_currency,
        total_cost_amount=dto.total_cost_amount,
        notes=dto.notes,
        created_at=dto.created_at,
    )


@router.get("", response_model=list[RepairOrderResponse])
async def list_repair_orders(
    use_case: Annotated[ListRepairOrdersUseCase, Depends(get_list_repair_orders_use_case)],
    asset_id: str | None = Query(None),
):
    dtos = await use_case.execute(asset_id=asset_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=RepairOrderResponse, status_code=201)
async def create_repair_order(
    body: RepairOrderCreate,
    use_case: Annotated[CreateRepairOrderUseCase, Depends(get_create_repair_order_use_case)],
):
    dto = await use_case.execute(
        RepairOrderCreateDTO(
            repair_number=body.repair_number,
            asset_id=body.asset_id,
            repair_type=body.repair_type,
            fault_report_id=body.fault_report_id,
            vendor_id=body.vendor_id,
            vendor_reference=body.vendor_reference,
            status=body.status,
            estimated_cost_amount=body.estimated_cost_amount,
            estimated_cost_currency=body.estimated_cost_currency,
            branch_id=body.branch_id,
            notes=body.notes,
        )
    )
    return _to_response(dto)


@router.get(
    "/{repair_order_id}/status-history",
    response_model=list[RepairOrderStatusHistoryResponse],
)
async def list_repair_order_status_history(
    repair_order_id: str,
    use_case: Annotated[
        ListRepairOrderStatusHistoryUseCase,
        Depends(get_list_repair_order_status_history_use_case),
    ],
):
    dtos = await use_case.execute(repair_order_id)
    return [_status_to_response(d) for d in dtos]


@router.get(
    "/{repair_order_id}/spare-part-usage",
    response_model=list[RepairSparePartUsageResponse],
)
async def list_repair_spare_part_usage(
    repair_order_id: str,
    use_case: Annotated[
        ListRepairSparePartUsageUseCase,
        Depends(get_list_repair_spare_part_usage_use_case),
    ],
):
    dtos = await use_case.execute(repair_order_id)
    return [_usage_to_response(d) for d in dtos]


@router.post(
    "/{repair_order_id}/spare-part-usage",
    response_model=RepairSparePartUsageResponse,
    status_code=201,
)
async def create_repair_spare_part_usage(
    repair_order_id: str,
    body: RepairSparePartUsageCreate,
    use_case: Annotated[
        CreateRepairSparePartUsageUseCase,
        Depends(get_create_repair_spare_part_usage_use_case),
    ],
):
    dto = await use_case.execute(
        RepairSparePartUsageCreateDTO(
            repair_order_id=repair_order_id,
            spare_part_id=body.spare_part_id,
            quantity=body.quantity,
            unit_cost_amount=body.unit_cost_amount,
            unit_cost_currency=body.unit_cost_currency,
            total_cost_amount=body.total_cost_amount,
            notes=body.notes,
        )
    )
    return _usage_to_response(dto)


@router.get("/{repair_order_id}", response_model=RepairOrderResponse)
async def get_repair_order(
    repair_order_id: str,
    repo: Annotated[RepairOrderRepository, Depends(get_repair_order_repository)],
):
    dto = await repo.get_by_id(repair_order_id)
    if dto is None:
        raise ResourceNotFoundException("repair_order", repair_order_id)
    return _to_response(dto)


@router.patch("/{repair_order_id}", response_model=RepairOrderResponse)
async def update_repair_order(
    repair_order_id: str,
    body: RepairOrderUpdate,
    use_case: Annotated[UpdateRepairOrderUseCase, Depends(get_update_repair_order_use_case)],
):
    dto = await use_case.execute(
        repair_order_id,
        RepairOrderUpdateDTO(
            status=body.status,
            vendor_id=body.vendor_id,
            vendor_reference=body.vendor_reference,
            approved_at=body.approved_at,
            started_at=body.started_at,
            completed_at=body.completed_at,
            estimated_cost_amount=body.estimated_cost_amount,
            estimated_cost_currency=body.estimated_cost_currency,
            actual_cost_amount=body.actual_cost_amount,
            actual_cost_currency=body.actual_cost_currency,
            branch_id=body.branch_id,
            notes=body.notes,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("repair_order", repair_order_id)
    return _to_response(dto)
