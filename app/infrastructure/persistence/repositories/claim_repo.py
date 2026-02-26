"""Claim repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.claim import ClaimCreate, ClaimResult
from app.domain.enums import ClaimStatus
from app.infrastructure.persistence.models.claim import Claim


def _to_result(c: Claim) -> ClaimResult:
    """Map ORM to DTO."""
    return ClaimResult(
        id=c.id,
        lpo_id=c.lpo_id,
        reference_number=c.reference_number,
        description=c.description,
        status=ClaimStatus(c.status),
        created_at=c.created_at,
        updated_at=c.updated_at,
    )


class ClaimRepository:
    """Implements IClaimRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> ClaimResult | None:
        """Return claim by id or None."""
        result = await self._session.execute(select(Claim).where(Claim.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list_by_lpo_id(self, lpo_id: str) -> list[ClaimResult]:
        """Return all claims for an LPO."""
        result = await self._session.execute(
            select(Claim)
            .where(Claim.lpo_id == lpo_id)
            .order_by(Claim.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(c) for c in rows]

    async def create(self, data: ClaimCreate) -> ClaimResult:
        """Create a claim (status OPEN)."""
        c = Claim(
            lpo_id=data.lpo_id,
            reference_number=data.reference_number,
            description=data.description or "",
            status=ClaimStatus.OPEN.value,
        )
        self._session.add(c)
        await self._session.flush()
        return _to_result(c)
