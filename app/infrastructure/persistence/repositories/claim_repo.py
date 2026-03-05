"""Claim repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.claim import ClaimCreate, ClaimResult
from app.domain.entities.claim import Claim as ClaimEntity
from app.domain.enums import ClaimStatus
from app.infrastructure.persistence.mappers.claim_mapper import (
    claim_to_entity,
    update_claim_orm_from_entity,
)
from app.infrastructure.persistence.models.claim import Claim as ClaimModel


def _to_result(c: ClaimModel) -> ClaimResult:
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
        result = await self._session.execute(select(ClaimModel).where(ClaimModel.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def get_entity_by_id(self, id: str) -> ClaimEntity | None:
        """Return claim as domain entity or None."""
        result = await self._session.execute(select(ClaimModel).where(ClaimModel.id == id))
        row = result.scalar_one_or_none()
        return claim_to_entity(row) if row else None

    async def list_by_lpo_id(self, lpo_id: str) -> list[ClaimResult]:
        """Return all claims for an LPO."""
        result = await self._session.execute(
            select(ClaimModel)
            .where(ClaimModel.lpo_id == lpo_id)
            .order_by(ClaimModel.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(c) for c in rows]

    async def create(self, data: ClaimCreate) -> ClaimResult:
        """Create a claim (status OPEN)."""
        c = ClaimModel(
            lpo_id=data.lpo_id,
            reference_number=data.reference_number,
            description=data.description or "",
            status=ClaimStatus.OPEN.value,
        )
        self._session.add(c)
        await self._session.flush()
        return _to_result(c)

    async def update_from_entity(self, entity: ClaimEntity) -> None:
        """Update persisted state from domain entity."""
        result = await self._session.execute(
            select(ClaimModel).where(ClaimModel.id == entity.id)
        )
        row = result.scalar_one_or_none()
        if row is not None:
            update_claim_orm_from_entity(row, entity)
            await self._session.flush()
