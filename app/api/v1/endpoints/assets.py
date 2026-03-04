"""Asset API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_asset_repository,
    get_create_asset_depreciation_schedule_use_case,
    get_create_asset_use_case,
    get_create_asset_valuation_history_use_case,
    get_list_asset_assignment_history_use_case,
    get_list_asset_depreciation_schedule_use_case,
    get_list_asset_status_history_use_case,
    get_list_asset_valuation_history_use_case,
    get_list_assets_use_case,
    get_update_asset_use_case,
)
from app.application.dtos.asset import (
    AssetCreate as AssetCreateDTO,
    AssetDepreciationScheduleCreate as AssetDepreciationScheduleCreateDTO,
    AssetUpdate as AssetUpdateDTO,
    AssetValuationHistoryCreate as AssetValuationHistoryCreateDTO,
)
from app.application.use_cases.asset import (
    CreateAssetDepreciationScheduleUseCase,
    CreateAssetUseCase,
    CreateAssetValuationHistoryUseCase,
    ListAssetAssignmentHistoryUseCase,
    ListAssetDepreciationScheduleUseCase,
    ListAssetStatusHistoryUseCase,
    ListAssetValuationHistoryUseCase,
    ListAssetsUseCase,
    UpdateAssetUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.asset_repo import AssetRepository
from app.schemas.asset import (
    AssetAssignmentHistoryResponse,
    AssetCreate,
    AssetDepreciationScheduleCreateRequest,
    AssetDepreciationScheduleResponse,
    AssetResponse,
    AssetStatusHistoryResponse,
    AssetUpdate,
    AssetValuationHistoryCreateRequest,
    AssetValuationHistoryResponse,
)

router = APIRouter()


def _to_response(dto):
    return AssetResponse(
        id=dto.id,
        asset_number=dto.asset_number,
        secondary_tag=dto.secondary_tag,
        serial_number=dto.serial_number,
        category_id=dto.category_id,
        name=dto.name,
        description=dto.description,
        model=dto.model,
        manufacturer=dto.manufacturer,
        status=dto.status,
        condition=dto.condition,
        tag_scheme_id=dto.tag_scheme_id,
        lpo_id=dto.lpo_id,
        supplier_id=dto.supplier_id,
        purchase_price_amount=dto.purchase_price_amount,
        purchase_price_currency=dto.purchase_price_currency,
        purchase_date=dto.purchase_date,
        received_date=dto.received_date,
        commissioned_at=dto.commissioned_at,
        retired_at=dto.retired_at,
        disposed_at=dto.disposed_at,
        disposal_method=dto.disposal_method,
        disposal_reference=dto.disposal_reference,
        current_book_value_amount=dto.current_book_value_amount,
        current_book_value_currency=dto.current_book_value_currency,
        last_valuation_at=dto.last_valuation_at,
        branch_id=dto.branch_id,
        cost_center_id=dto.cost_center_id,
        custodian_user_id=dto.custodian_user_id,
        accountable_user_id=dto.accountable_user_id,
        owning_branch_id=dto.owning_branch_id,
        parent_asset_id=dto.parent_asset_id,
        is_component=dto.is_component,
        notes=dto.notes,
        soft_deleted_at=dto.soft_deleted_at,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def _status_to_response(dto):
    return AssetStatusHistoryResponse(
        id=dto.id,
        asset_id=dto.asset_id,
        from_status=dto.from_status,
        to_status=dto.to_status,
        effective_at=dto.effective_at,
        reason_code=dto.reason_code,
        reason_notes=dto.reason_notes,
        changed_by=dto.changed_by,
    )


def _assignment_to_response(dto):
    return AssetAssignmentHistoryResponse(
        id=dto.id,
        asset_id=dto.asset_id,
        assignment_type=dto.assignment_type,
        user_id=dto.user_id,
        branch_id=dto.branch_id,
        cost_center_id=dto.cost_center_id,
        assigned_at=dto.assigned_at,
        unassigned_at=dto.unassigned_at,
        assigned_by=dto.assigned_by,
        notes=dto.notes,
    )


def _depreciation_to_response(dto):
    return AssetDepreciationScheduleResponse(
        id=dto.id,
        asset_id=dto.asset_id,
        period_start=dto.period_start,
        period_end=dto.period_end,
        opening_book_value=dto.opening_book_value,
        depreciation_amount=dto.depreciation_amount,
        closing_book_value=dto.closing_book_value,
        currency=dto.currency,
        method=dto.method,
        useful_life_years=dto.useful_life_years,
        posted_to_gl=dto.posted_to_gl,
        gl_journal_ref=dto.gl_journal_ref,
        created_at=dto.created_at,
        created_by=dto.created_by,
    )


def _valuation_to_response(dto):
    return AssetValuationHistoryResponse(
        id=dto.id,
        asset_id=dto.asset_id,
        as_at_date=dto.as_at_date,
        book_value_amount=dto.book_value_amount,
        currency=dto.currency,
        valuation_type=dto.valuation_type,
        reason=dto.reason,
        created_at=dto.created_at,
        created_by=dto.created_by,
    )


@router.get("", response_model=list[AssetResponse])
async def list_assets(
    use_case: Annotated[ListAssetsUseCase, Depends(get_list_assets_use_case)],
    include_soft_deleted: bool = Query(False, description="Include soft-deleted assets"),
) -> list[AssetResponse]:
    """List all assets. Optionally include soft-deleted."""
    dtos = await use_case.execute(include_soft_deleted=include_soft_deleted)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=AssetResponse, status_code=201)
async def create_asset(
    body: AssetCreate,
    use_case: Annotated[CreateAssetUseCase, Depends(get_create_asset_use_case)],
) -> AssetResponse:
    """Create an asset. Asset number, category_id and name required."""
    dto = await use_case.execute(
        AssetCreateDTO(
            asset_number=body.asset_number,
            category_id=body.category_id,
            name=body.name,
            secondary_tag=body.secondary_tag,
            serial_number=body.serial_number,
            description=body.description,
            model=body.model,
            manufacturer=body.manufacturer,
            status=body.status,
            condition=body.condition,
            tag_scheme_id=body.tag_scheme_id,
            lpo_id=body.lpo_id,
            supplier_id=body.supplier_id,
            purchase_price_amount=body.purchase_price_amount,
            purchase_price_currency=body.purchase_price_currency,
            purchase_date=body.purchase_date,
            received_date=body.received_date,
            commissioned_at=body.commissioned_at,
            retired_at=body.retired_at,
            disposed_at=body.disposed_at,
            disposal_method=body.disposal_method,
            disposal_reference=body.disposal_reference,
            current_book_value_amount=body.current_book_value_amount,
            current_book_value_currency=body.current_book_value_currency,
            last_valuation_at=body.last_valuation_at,
            branch_id=body.branch_id,
            cost_center_id=body.cost_center_id,
            custodian_user_id=body.custodian_user_id,
            accountable_user_id=body.accountable_user_id,
            owning_branch_id=body.owning_branch_id,
            parent_asset_id=body.parent_asset_id,
            is_component=body.is_component,
            notes=body.notes,
        )
    )
    return _to_response(dto)


@router.get(
    "/{asset_id}/status-history",
    response_model=list[AssetStatusHistoryResponse],
)
async def list_asset_status_history(
    asset_id: str,
    use_case: Annotated[
        ListAssetStatusHistoryUseCase, Depends(get_list_asset_status_history_use_case)
    ],
) -> list[AssetStatusHistoryResponse]:
    """List status history for an asset. Most recent first."""
    dtos = await use_case.execute(asset_id)
    return [_status_to_response(d) for d in dtos]


@router.get(
    "/{asset_id}/assignment-history",
    response_model=list[AssetAssignmentHistoryResponse],
)
async def list_asset_assignment_history(
    asset_id: str,
    use_case: Annotated[
        ListAssetAssignmentHistoryUseCase,
        Depends(get_list_asset_assignment_history_use_case),
    ],
) -> list[AssetAssignmentHistoryResponse]:
    """List assignment history for an asset. Most recent first."""
    dtos = await use_case.execute(asset_id)
    return [_assignment_to_response(d) for d in dtos]


@router.get(
    "/{asset_id}/depreciation-schedule",
    response_model=list[AssetDepreciationScheduleResponse],
)
async def list_asset_depreciation_schedule(
    asset_id: str,
    use_case: Annotated[
        ListAssetDepreciationScheduleUseCase,
        Depends(get_list_asset_depreciation_schedule_use_case),
    ],
) -> list[AssetDepreciationScheduleResponse]:
    """List depreciation schedule for an asset. Most recent period first."""
    dtos = await use_case.execute(asset_id)
    return [_depreciation_to_response(d) for d in dtos]


@router.post(
    "/{asset_id}/depreciation-schedule",
    response_model=AssetDepreciationScheduleResponse,
    status_code=201,
)
async def create_asset_depreciation_schedule(
    asset_id: str,
    body: AssetDepreciationScheduleCreateRequest,
    use_case: Annotated[
        CreateAssetDepreciationScheduleUseCase,
        Depends(get_create_asset_depreciation_schedule_use_case),
    ],
) -> AssetDepreciationScheduleResponse:
    """Create a depreciation schedule row for an asset."""
    dto = await use_case.execute(
        AssetDepreciationScheduleCreateDTO(
            asset_id=asset_id,
            period_start=body.period_start,
            period_end=body.period_end,
            opening_book_value=body.opening_book_value,
            depreciation_amount=body.depreciation_amount,
            closing_book_value=body.closing_book_value,
            currency=body.currency,
            method=body.method,
            useful_life_years=body.useful_life_years,
            posted_to_gl=body.posted_to_gl,
            gl_journal_ref=body.gl_journal_ref,
            created_by=body.created_by,
        )
    )
    return _depreciation_to_response(dto)


@router.get(
    "/{asset_id}/valuation-history",
    response_model=list[AssetValuationHistoryResponse],
)
async def list_asset_valuation_history(
    asset_id: str,
    use_case: Annotated[
        ListAssetValuationHistoryUseCase,
        Depends(get_list_asset_valuation_history_use_case),
    ],
) -> list[AssetValuationHistoryResponse]:
    """List valuation history for an asset. Most recent first."""
    dtos = await use_case.execute(asset_id)
    return [_valuation_to_response(d) for d in dtos]


@router.post(
    "/{asset_id}/valuation-history",
    response_model=AssetValuationHistoryResponse,
    status_code=201,
)
async def create_asset_valuation_history(
    asset_id: str,
    body: AssetValuationHistoryCreateRequest,
    use_case: Annotated[
        CreateAssetValuationHistoryUseCase,
        Depends(get_create_asset_valuation_history_use_case),
    ],
) -> AssetValuationHistoryResponse:
    """Create a valuation history entry for an asset."""
    dto = await use_case.execute(
        AssetValuationHistoryCreateDTO(
            asset_id=asset_id,
            as_at_date=body.as_at_date,
            book_value_amount=body.book_value_amount,
            currency=body.currency,
            valuation_type=body.valuation_type,
            reason=body.reason,
            created_by=body.created_by,
        )
    )
    return _valuation_to_response(dto)


@router.get("/{asset_id}", response_model=AssetResponse)
async def get_asset(
    asset_id: str,
    repo: Annotated[AssetRepository, Depends(get_asset_repository)],
) -> AssetResponse:
    """Get an asset by id."""
    dto = await repo.get_by_id(asset_id)
    if dto is None:
        raise ResourceNotFoundException("asset", asset_id)
    return _to_response(dto)


@router.patch("/{asset_id}", response_model=AssetResponse)
async def update_asset(
    asset_id: str,
    body: AssetUpdate,
    use_case: Annotated[UpdateAssetUseCase, Depends(get_update_asset_use_case)],
) -> AssetResponse:
    """Update an asset. Only provided fields are updated."""
    dto = await use_case.execute(
        asset_id,
        AssetUpdateDTO(
            asset_number=body.asset_number,
            secondary_tag=body.secondary_tag,
            serial_number=body.serial_number,
            category_id=body.category_id,
            name=body.name,
            description=body.description,
            model=body.model,
            manufacturer=body.manufacturer,
            status=body.status,
            condition=body.condition,
            tag_scheme_id=body.tag_scheme_id,
            lpo_id=body.lpo_id,
            supplier_id=body.supplier_id,
            purchase_price_amount=body.purchase_price_amount,
            purchase_price_currency=body.purchase_price_currency,
            purchase_date=body.purchase_date,
            received_date=body.received_date,
            commissioned_at=body.commissioned_at,
            retired_at=body.retired_at,
            disposed_at=body.disposed_at,
            disposal_method=body.disposal_method,
            disposal_reference=body.disposal_reference,
            current_book_value_amount=body.current_book_value_amount,
            current_book_value_currency=body.current_book_value_currency,
            last_valuation_at=body.last_valuation_at,
            branch_id=body.branch_id,
            cost_center_id=body.cost_center_id,
            custodian_user_id=body.custodian_user_id,
            accountable_user_id=body.accountable_user_id,
            owning_branch_id=body.owning_branch_id,
            parent_asset_id=body.parent_asset_id,
            is_component=body.is_component,
            notes=body.notes,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("asset", asset_id)
    return _to_response(dto)
