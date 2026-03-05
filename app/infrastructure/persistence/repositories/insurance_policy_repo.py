"""Insurance policy repository implementation."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.insurance import (
    InsurancePolicyAssetCreate,
    InsurancePolicyAssetResult,
    InsurancePolicyCreate,
    InsurancePolicyResult,
    InsurancePolicyUpdate,
    InsuranceEndorsementCreate,
    InsuranceEndorsementResult,
)
from app.infrastructure.persistence.models.insurance_policy import InsurancePolicy
from app.infrastructure.persistence.models.insurance_policy_asset import (
    InsurancePolicyAsset,
)
from app.infrastructure.persistence.models.insurance_endorsement import (
    InsuranceEndorsement,
)


def _policy_to_result(p: InsurancePolicy) -> InsurancePolicyResult:
    from decimal import Decimal

    return InsurancePolicyResult(
        id=p.id,
        policy_number=p.policy_number,
        insurer_vendor_id=p.insurer_vendor_id,
        policy_type=p.policy_type,
        start_date=p.start_date,
        end_date=p.end_date,
        total_sum_insured_amount=(
            Decimal(str(p.total_sum_insured_amount))
            if p.total_sum_insured_amount is not None
            else None
        ),
        total_sum_insured_currency=p.total_sum_insured_currency,
        premium_amount=(
            Decimal(str(p.premium_amount)) if p.premium_amount is not None else None
        ),
        premium_currency=p.premium_currency,
        deductible_amount=(
            Decimal(str(p.deductible_amount))
            if p.deductible_amount is not None
            else None
        ),
        status=p.status,
        notes=p.notes,
        created_at=p.created_at,
        updated_at=p.updated_at,
    )


def _asset_to_result(a: InsurancePolicyAsset) -> InsurancePolicyAssetResult:
    from decimal import Decimal

    return InsurancePolicyAssetResult(
        id=a.id,
        insurance_policy_id=a.insurance_policy_id,
        asset_id=a.asset_id,
        asset_category_id=a.asset_category_id,
        sum_insured_amount=(
            Decimal(str(a.sum_insured_amount))
            if a.sum_insured_amount is not None
            else None
        ),
        sum_insured_currency=a.sum_insured_currency,
        created_at=a.created_at,
    )


def _endorsement_to_result(e: InsuranceEndorsement) -> InsuranceEndorsementResult:
    return InsuranceEndorsementResult(
        id=e.id,
        insurance_policy_id=e.insurance_policy_id,
        endorsement_number=e.endorsement_number,
        effective_date=e.effective_date,
        description=e.description,
        change_type=e.change_type,
        created_at=e.created_at,
        created_by=e.created_by,
    )


class InsurancePolicyRepository:
    """Implements IInsurancePolicyRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> InsurancePolicyResult | None:
        result = await self._session.execute(
            select(InsurancePolicy).where(InsurancePolicy.id == id)
        )
        row = result.scalar_one_or_none()
        return _policy_to_result(row) if row else None

    async def list(
        self,
        insurer_vendor_id: str | None = None,
        status: str | None = None,
    ) -> list[InsurancePolicyResult]:
        q = select(InsurancePolicy).order_by(InsurancePolicy.start_date.desc())
        if insurer_vendor_id is not None:
            q = q.where(InsurancePolicy.insurer_vendor_id == insurer_vendor_id)
        if status is not None:
            q = q.where(InsurancePolicy.status == status)
        result = await self._session.execute(q)
        return [_policy_to_result(p) for p in result.scalars().all()]

    async def create(self, data: InsurancePolicyCreate) -> InsurancePolicyResult:
        from decimal import Decimal

        p = InsurancePolicy(
            policy_number=data.policy_number.strip(),
            insurer_vendor_id=data.insurer_vendor_id,
            policy_type=data.policy_type.strip(),
            start_date=data.start_date,
            end_date=data.end_date,
            total_sum_insured_amount=(
                float(data.total_sum_insured_amount)
                if data.total_sum_insured_amount is not None
                else None
            ),
            total_sum_insured_currency=data.total_sum_insured_currency,
            premium_amount=(
                float(data.premium_amount) if data.premium_amount is not None else None
            ),
            premium_currency=data.premium_currency,
            deductible_amount=(
                float(data.deductible_amount)
                if data.deductible_amount is not None
                else None
            ),
            status=data.status,
            notes=data.notes.strip() if data.notes else None,
            created_by=data.created_by,
            updated_by=data.updated_by,
        )
        self._session.add(p)
        await self._session.flush()
        return _policy_to_result(p)

    async def update(
        self, id: str, data: InsurancePolicyUpdate
    ) -> InsurancePolicyResult | None:
        result = await self._session.execute(
            select(InsurancePolicy).where(InsurancePolicy.id == id)
        )
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.status is not None:
            row.status = data.status
        if data.total_sum_insured_amount is not None:
            row.total_sum_insured_amount = float(data.total_sum_insured_amount)
        if data.total_sum_insured_currency is not None:
            row.total_sum_insured_currency = data.total_sum_insured_currency
        if data.premium_amount is not None:
            row.premium_amount = float(data.premium_amount)
        if data.premium_currency is not None:
            row.premium_currency = data.premium_currency
        if data.deductible_amount is not None:
            row.deductible_amount = float(data.deductible_amount)
        if data.notes is not None:
            row.notes = data.notes.strip() or None
        if data.updated_by is not None:
            row.updated_by = data.updated_by
        await self._session.flush()
        return _policy_to_result(row)

    async def list_assets(
        self, insurance_policy_id: str
    ) -> list[InsurancePolicyAssetResult]:
        result = await self._session.execute(
            select(InsurancePolicyAsset)
            .where(InsurancePolicyAsset.insurance_policy_id == insurance_policy_id)
            .order_by(InsurancePolicyAsset.created_at.asc())
        )
        return [_asset_to_result(a) for a in result.scalars().all()]

    async def create_asset(
        self, data: InsurancePolicyAssetCreate
    ) -> InsurancePolicyAssetResult:
        a = InsurancePolicyAsset(
            insurance_policy_id=data.insurance_policy_id,
            asset_id=data.asset_id,
            asset_category_id=data.asset_category_id,
            sum_insured_amount=(
                float(data.sum_insured_amount)
                if data.sum_insured_amount is not None
                else None
            ),
            sum_insured_currency=data.sum_insured_currency,
        )
        self._session.add(a)
        await self._session.flush()
        return _asset_to_result(a)

    async def list_endorsements(
        self, insurance_policy_id: str
    ) -> list[InsuranceEndorsementResult]:
        result = await self._session.execute(
            select(InsuranceEndorsement)
            .where(
                InsuranceEndorsement.insurance_policy_id == insurance_policy_id
            )
            .order_by(InsuranceEndorsement.effective_date.desc())
        )
        return [_endorsement_to_result(e) for e in result.scalars().all()]

    async def create_endorsement(
        self, data: InsuranceEndorsementCreate
    ) -> InsuranceEndorsementResult:
        e = InsuranceEndorsement(
            insurance_policy_id=data.insurance_policy_id,
            endorsement_number=data.endorsement_number.strip(),
            effective_date=data.effective_date,
            description=data.description.strip() if data.description else None,
            change_type=data.change_type.strip() if data.change_type else None,
            created_by=data.created_by,
        )
        self._session.add(e)
        await self._session.flush()
        return _endorsement_to_result(e)
