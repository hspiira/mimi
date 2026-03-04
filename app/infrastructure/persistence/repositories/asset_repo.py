"""Asset repository implementation."""

from __future__ import annotations

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.asset import (
    AssetAssignmentHistoryResult,
    AssetCreate,
    AssetDepreciationScheduleCreate,
    AssetDepreciationScheduleResult,
    AssetResult,
    AssetStatusHistoryResult,
    AssetUpdate,
    AssetValuationHistoryCreate,
    AssetValuationHistoryResult,
)
from app.infrastructure.persistence.models.asset import Asset
from app.infrastructure.persistence.models.asset_assignment_history import (
    AssetAssignmentHistory,
)
from app.infrastructure.persistence.models.asset_depreciation_schedule import (
    AssetDepreciationSchedule,
)
from app.infrastructure.persistence.models.asset_status_history import (
    AssetStatusHistory,
)
from app.infrastructure.persistence.models.asset_valuation_history import (
    AssetValuationHistory,
)


def _float(v: Decimal | None) -> float | None:
    if v is None:
        return None
    return float(v)


def _to_result(a: Asset) -> AssetResult:
    return AssetResult(
        id=a.id,
        asset_number=a.asset_number,
        secondary_tag=a.secondary_tag,
        serial_number=a.serial_number,
        category_id=a.category_id,
        name=a.name,
        description=a.description,
        model=a.model,
        manufacturer=a.manufacturer,
        status=a.status,
        condition=a.condition,
        tag_scheme_id=a.tag_scheme_id,
        lpo_id=a.lpo_id,
        supplier_id=a.supplier_id,
        purchase_price_amount=_float(a.purchase_price_amount),
        purchase_price_currency=a.purchase_price_currency,
        purchase_date=a.purchase_date,
        received_date=a.received_date,
        commissioned_at=a.commissioned_at,
        retired_at=a.retired_at,
        disposed_at=a.disposed_at,
        disposal_method=a.disposal_method,
        disposal_reference=a.disposal_reference,
        current_book_value_amount=_float(a.current_book_value_amount),
        current_book_value_currency=a.current_book_value_currency,
        last_valuation_at=a.last_valuation_at,
        branch_id=a.branch_id,
        cost_center_id=a.cost_center_id,
        custodian_user_id=a.custodian_user_id,
        accountable_user_id=a.accountable_user_id,
        owning_branch_id=a.owning_branch_id,
        parent_asset_id=a.parent_asset_id,
        is_component=a.is_component,
        notes=a.notes,
        soft_deleted_at=a.soft_deleted_at,
        created_at=a.created_at,
        updated_at=a.updated_at,
    )


def _to_status_result(h: AssetStatusHistory) -> AssetStatusHistoryResult:
    return AssetStatusHistoryResult(
        id=h.id,
        asset_id=h.asset_id,
        from_status=h.from_status,
        to_status=h.to_status,
        effective_at=h.effective_at,
        reason_code=h.reason_code,
        reason_notes=h.reason_notes,
        changed_by=h.changed_by,
    )


def _to_assignment_result(h: AssetAssignmentHistory) -> AssetAssignmentHistoryResult:
    return AssetAssignmentHistoryResult(
        id=h.id,
        asset_id=h.asset_id,
        assignment_type=h.assignment_type,
        user_id=h.user_id,
        branch_id=h.branch_id,
        cost_center_id=h.cost_center_id,
        assigned_at=h.assigned_at,
        unassigned_at=h.unassigned_at,
        assigned_by=h.assigned_by,
        notes=h.notes,
    )


def _to_depreciation_result(d: AssetDepreciationSchedule) -> AssetDepreciationScheduleResult:
    return AssetDepreciationScheduleResult(
        id=d.id,
        asset_id=d.asset_id,
        period_start=d.period_start,
        period_end=d.period_end,
        opening_book_value=float(d.opening_book_value),
        depreciation_amount=float(d.depreciation_amount),
        closing_book_value=float(d.closing_book_value),
        currency=d.currency,
        method=d.method,
        useful_life_years=float(d.useful_life_years) if d.useful_life_years is not None else None,
        posted_to_gl=d.posted_to_gl,
        gl_journal_ref=d.gl_journal_ref,
        created_at=d.created_at,
        created_by=d.created_by,
    )


def _to_valuation_result(v: AssetValuationHistory) -> AssetValuationHistoryResult:
    return AssetValuationHistoryResult(
        id=v.id,
        asset_id=v.asset_id,
        as_at_date=v.as_at_date,
        book_value_amount=float(v.book_value_amount),
        currency=v.currency,
        valuation_type=v.valuation_type,
        reason=v.reason,
        created_at=v.created_at,
        created_by=v.created_by,
    )


class AssetRepository:
    """Implements IAssetRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> AssetResult | None:
        result = await self._session.execute(select(Asset).where(Asset.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self, include_soft_deleted: bool = False) -> list[AssetResult]:
        q = select(Asset).order_by(Asset.asset_number)
        if not include_soft_deleted:
            q = q.where(Asset.soft_deleted_at.is_(None))
        result = await self._session.execute(q)
        return [_to_result(a) for a in result.scalars().all()]

    async def create(self, data: AssetCreate) -> AssetResult:
        asset = Asset(
            asset_number=data.asset_number.strip(),
            category_id=data.category_id,
            name=data.name.strip(),
            secondary_tag=data.secondary_tag.strip() if data.secondary_tag else None,
            serial_number=data.serial_number.strip() if data.serial_number else None,
            description=data.description.strip() if data.description else None,
            model=data.model.strip() if data.model else None,
            manufacturer=data.manufacturer.strip() if data.manufacturer else None,
            status=data.status,
            condition=data.condition,
            tag_scheme_id=data.tag_scheme_id,
            lpo_id=data.lpo_id,
            supplier_id=data.supplier_id,
            purchase_price_amount=data.purchase_price_amount,
            purchase_price_currency=data.purchase_price_currency,
            purchase_date=data.purchase_date,
            received_date=data.received_date,
            commissioned_at=data.commissioned_at,
            retired_at=data.retired_at,
            disposed_at=data.disposed_at,
            disposal_method=data.disposal_method,
            disposal_reference=data.disposal_reference,
            current_book_value_amount=data.current_book_value_amount,
            current_book_value_currency=data.current_book_value_currency,
            last_valuation_at=data.last_valuation_at,
            branch_id=data.branch_id,
            cost_center_id=data.cost_center_id,
            custodian_user_id=data.custodian_user_id,
            accountable_user_id=data.accountable_user_id,
            owning_branch_id=data.owning_branch_id,
            parent_asset_id=data.parent_asset_id,
            is_component=data.is_component,
            notes=data.notes.strip() if data.notes else None,
        )
        self._session.add(asset)
        await self._session.flush()
        return _to_result(asset)

    async def update(self, id: str, data: AssetUpdate) -> AssetResult | None:
        result = await self._session.execute(select(Asset).where(Asset.id == id))
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.asset_number is not None:
            row.asset_number = data.asset_number.strip()
        if data.secondary_tag is not None:
            row.secondary_tag = data.secondary_tag.strip() or None
        if data.serial_number is not None:
            row.serial_number = data.serial_number.strip() or None
        if data.category_id is not None:
            row.category_id = data.category_id
        if data.name is not None:
            row.name = data.name.strip()
        if data.description is not None:
            row.description = data.description.strip() or None
        if data.model is not None:
            row.model = data.model.strip() or None
        if data.manufacturer is not None:
            row.manufacturer = data.manufacturer.strip() or None
        if data.status is not None:
            row.status = data.status
        if data.condition is not None:
            row.condition = data.condition
        if data.tag_scheme_id is not None:
            row.tag_scheme_id = data.tag_scheme_id
        if data.lpo_id is not None:
            row.lpo_id = data.lpo_id
        if data.supplier_id is not None:
            row.supplier_id = data.supplier_id
        if data.purchase_price_amount is not None:
            row.purchase_price_amount = data.purchase_price_amount
        if data.purchase_price_currency is not None:
            row.purchase_price_currency = data.purchase_price_currency
        if data.purchase_date is not None:
            row.purchase_date = data.purchase_date
        if data.received_date is not None:
            row.received_date = data.received_date
        if data.commissioned_at is not None:
            row.commissioned_at = data.commissioned_at
        if data.retired_at is not None:
            row.retired_at = data.retired_at
        if data.disposed_at is not None:
            row.disposed_at = data.disposed_at
        if data.disposal_method is not None:
            row.disposal_method = data.disposal_method
        if data.disposal_reference is not None:
            row.disposal_reference = data.disposal_reference
        if data.current_book_value_amount is not None:
            row.current_book_value_amount = data.current_book_value_amount
        if data.current_book_value_currency is not None:
            row.current_book_value_currency = data.current_book_value_currency
        if data.last_valuation_at is not None:
            row.last_valuation_at = data.last_valuation_at
        if data.branch_id is not None:
            row.branch_id = data.branch_id
        if data.cost_center_id is not None:
            row.cost_center_id = data.cost_center_id
        if data.custodian_user_id is not None:
            row.custodian_user_id = data.custodian_user_id
        if data.accountable_user_id is not None:
            row.accountable_user_id = data.accountable_user_id
        if data.owning_branch_id is not None:
            row.owning_branch_id = data.owning_branch_id
        if data.parent_asset_id is not None:
            row.parent_asset_id = data.parent_asset_id
        if data.is_component is not None:
            row.is_component = data.is_component
        if data.notes is not None:
            row.notes = data.notes.strip() or None
        await self._session.flush()
        return _to_result(row)

    async def list_status_history(self, asset_id: str) -> list[AssetStatusHistoryResult]:
        result = await self._session.execute(
            select(AssetStatusHistory)
            .where(AssetStatusHistory.asset_id == asset_id)
            .order_by(AssetStatusHistory.effective_at.desc())
        )
        return [_to_status_result(h) for h in result.scalars().all()]

    async def list_assignment_history(
        self, asset_id: str
    ) -> list[AssetAssignmentHistoryResult]:
        result = await self._session.execute(
            select(AssetAssignmentHistory)
            .where(AssetAssignmentHistory.asset_id == asset_id)
            .order_by(AssetAssignmentHistory.assigned_at.desc())
        )
        return [_to_assignment_result(h) for h in result.scalars().all()]

    async def list_depreciation_schedule(
        self, asset_id: str
    ) -> list[AssetDepreciationScheduleResult]:
        result = await self._session.execute(
            select(AssetDepreciationSchedule)
            .where(AssetDepreciationSchedule.asset_id == asset_id)
            .order_by(AssetDepreciationSchedule.period_start.desc())
        )
        return [_to_depreciation_result(d) for d in result.scalars().all()]

    async def list_valuation_history(
        self, asset_id: str
    ) -> list[AssetValuationHistoryResult]:
        result = await self._session.execute(
            select(AssetValuationHistory)
            .where(AssetValuationHistory.asset_id == asset_id)
            .order_by(AssetValuationHistory.as_at_date.desc())
        )
        return [_to_valuation_result(v) for v in result.scalars().all()]

    async def create_depreciation_schedule(
        self, data: AssetDepreciationScheduleCreate
    ) -> AssetDepreciationScheduleResult:
        row = AssetDepreciationSchedule(
            asset_id=data.asset_id,
            period_start=data.period_start,
            period_end=data.period_end,
            opening_book_value=data.opening_book_value,
            depreciation_amount=data.depreciation_amount,
            closing_book_value=data.closing_book_value,
            currency=data.currency,
            method=data.method,
            useful_life_years=data.useful_life_years,
            posted_to_gl=data.posted_to_gl,
            gl_journal_ref=data.gl_journal_ref,
            created_by=data.created_by,
        )
        self._session.add(row)
        await self._session.flush()
        return _to_depreciation_result(row)

    async def create_valuation_history(
        self, data: AssetValuationHistoryCreate
    ) -> AssetValuationHistoryResult:
        row = AssetValuationHistory(
            asset_id=data.asset_id,
            as_at_date=data.as_at_date,
            book_value_amount=data.book_value_amount,
            currency=data.currency,
            valuation_type=data.valuation_type,
            reason=data.reason,
            created_by=data.created_by,
        )
        self._session.add(row)
        await self._session.flush()
        return _to_valuation_result(row)
