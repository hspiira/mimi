"""Insurance claim repository implementation."""

from __future__ import annotations


from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.insurance import (
    InsuranceClaimCreate,
    InsuranceClaimResult,
    InsuranceClaimUpdate,
    InsuranceClaimPayoutCreate,
    InsuranceClaimPayoutResult,
)
from app.infrastructure.persistence.models.insurance_claim import InsuranceClaim
from app.infrastructure.persistence.models.insurance_claim_payout import (
    InsuranceClaimPayout,
)


def _claim_to_result(c: InsuranceClaim) -> InsuranceClaimResult:
    return InsuranceClaimResult(
        id=c.id,
        claim_number=c.claim_number,
        insurance_policy_id=c.insurance_policy_id,
        asset_id=c.asset_id,
        claim_type=c.claim_type,
        incident_date=c.incident_date,
        incident_description=c.incident_description,
        reported_to_insurer_at=c.reported_to_insurer_at,
        status=c.status,
        claimed_amount=(
            Decimal(str(c.claimed_amount)) if c.claimed_amount is not None else None
        ),
        claimed_currency=c.claimed_currency,
        approved_amount=(
            Decimal(str(c.approved_amount)) if c.approved_amount is not None else None
        ),
        paid_amount=(
            Decimal(str(c.paid_amount)) if c.paid_amount is not None else None
        ),
        rejection_reason=c.rejection_reason,
        closed_at=c.closed_at,
        notes=c.notes,
        created_at=c.created_at,
        updated_at=c.updated_at,
    )


def _payout_to_result(p: InsuranceClaimPayout) -> InsuranceClaimPayoutResult:
    return InsuranceClaimPayoutResult(
        id=p.id,
        insurance_claim_id=p.insurance_claim_id,
        payout_date=p.payout_date,
        amount=Decimal(str(p.amount)),
        currency=p.currency,
        reference=p.reference,
        payment_method=p.payment_method,
        reconciled_at=p.reconciled_at,
        created_at=p.created_at,
        created_by=p.created_by,
    )


class InsuranceClaimRepository:
    """Implements IInsuranceClaimRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> InsuranceClaimResult | None:
        result = await self._session.execute(
            select(InsuranceClaim).where(InsuranceClaim.id == id)
        )
        row = result.scalar_one_or_none()
        return _claim_to_result(row) if row else None

    async def list(
        self,
        insurance_policy_id: str | None = None,
        status: str | None = None,
    ) -> list[InsuranceClaimResult]:
        q = select(InsuranceClaim).order_by(InsuranceClaim.created_at.desc())
        if insurance_policy_id is not None:
            q = q.where(InsuranceClaim.insurance_policy_id == insurance_policy_id)
        if status is not None:
            q = q.where(InsuranceClaim.status == status)
        result = await self._session.execute(q)
        return [_claim_to_result(c) for c in result.scalars().all()]

    async def create(self, data: InsuranceClaimCreate) -> InsuranceClaimResult:
        c = InsuranceClaim(
            claim_number=data.claim_number.strip(),
            insurance_policy_id=data.insurance_policy_id,
            asset_id=data.asset_id,
            claim_type=data.claim_type.strip(),
            incident_date=data.incident_date,
            incident_description=(
                data.incident_description.strip()
                if data.incident_description
                else None
            ),
            reported_to_insurer_at=data.reported_to_insurer_at,
            status=data.status,
            claimed_amount=(
                float(data.claimed_amount) if data.claimed_amount is not None else None
            ),
            claimed_currency=data.claimed_currency,
            notes=data.notes.strip() if data.notes else None,
            created_by=data.created_by,
            updated_by=data.updated_by,
        )
        self._session.add(c)
        await self._session.flush()
        return _claim_to_result(c)

    async def update(
        self, id: str, data: InsuranceClaimUpdate
    ) -> InsuranceClaimResult | None:
        result = await self._session.execute(
            select(InsuranceClaim).where(InsuranceClaim.id == id)
        )
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.status is not None:
            row.status = data.status
        if data.approved_amount is not None:
            row.approved_amount = float(data.approved_amount)
        if data.paid_amount is not None:
            row.paid_amount = float(data.paid_amount)
        if data.rejection_reason is not None:
            row.rejection_reason = data.rejection_reason.strip() or None
        if data.closed_at is not None:
            row.closed_at = data.closed_at
        if data.notes is not None:
            row.notes = data.notes.strip() or None
        if data.updated_by is not None:
            row.updated_by = data.updated_by
        await self._session.flush()
        return _claim_to_result(row)

    async def list_payouts(
        self, insurance_claim_id: str
    ) -> list[InsuranceClaimPayoutResult]:
        result = await self._session.execute(
            select(InsuranceClaimPayout)
            .where(InsuranceClaimPayout.insurance_claim_id == insurance_claim_id)
            .order_by(InsuranceClaimPayout.payout_date.desc())
        )
        return [_payout_to_result(p) for p in result.scalars().all()]

    async def create_payout(
        self, data: InsuranceClaimPayoutCreate
    ) -> InsuranceClaimPayoutResult:
        result = await self._session.execute(
            select(InsuranceClaim).where(
                InsuranceClaim.id == data.insurance_claim_id
            )
        )
        claim = result.scalar_one_or_none()
        if claim is None:
            raise ValueError("Claim not found")
        current_paid = (
            Decimal("0")
            if claim.paid_amount is None
            else Decimal(str(claim.paid_amount))
        )
        approved = (
            None
            if claim.approved_amount is None
            else Decimal(str(claim.approved_amount))
        )
        new_total = current_paid + data.amount
        if approved is not None and new_total > approved:
            raise ValueError(
                f"Payout would exceed approved amount: {new_total} > {approved}"
            )
        p = InsuranceClaimPayout(
            insurance_claim_id=data.insurance_claim_id,
            payout_date=data.payout_date,
            amount=float(data.amount),
            currency=data.currency.strip(),
            reference=data.reference.strip() if data.reference else None,
            payment_method=(
                data.payment_method.strip() if data.payment_method else None
            ),
            created_by=data.created_by,
        )
        self._session.add(p)
        await self._session.flush()
        claim.paid_amount = float(new_total)
        await self._session.flush()
        return _payout_to_result(p)
