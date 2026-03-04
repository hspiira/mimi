"""LPO repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.lpo import LpoResult
from app.domain.entities.lpo import Lpo as LpoEntity
from app.domain.enums import LpoStatus
from app.infrastructure.persistence.mappers.lpo_mapper import (
    lpo_to_entity,
    update_lpo_orm_from_entity,
)
from app.infrastructure.persistence.models.lpo import Lpo as LpoModel


def _to_result(l: LpoModel) -> LpoResult:
    """Map ORM to DTO."""
    return LpoResult(
        id=l.id,
        lpo_number=l.lpo_number,
        quotation_id=l.quotation_id,
        purchase_request_id=l.purchase_request_id,
        supplier_id=l.supplier_id,
        amount_minor=l.amount_minor,
        currency=l.currency,
        status=LpoStatus(l.status),
        issued_at=l.issued_at,
        created_at=l.created_at,
        updated_at=l.updated_at,
    )


class LpoRepository:
    """Implements ILpoRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> LpoResult | None:
        """Return LPO by id or None."""
        result = await self._session.execute(select(LpoModel).where(LpoModel.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def get_entity_by_id(self, id: str) -> LpoEntity | None:
        """Return LPO as domain entity or None."""
        result = await self._session.execute(select(LpoModel).where(LpoModel.id == id))
        row = result.scalar_one_or_none()
        return lpo_to_entity(row) if row else None

    async def list(self) -> list[LpoResult]:
        """Return all LPOs."""
        result = await self._session.execute(
            select(LpoModel).order_by(LpoModel.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(l) for l in rows]

    async def create(
        self,
        lpo_number: str,
        quotation_id: str,
        purchase_request_id: str,
        supplier_id: str,
        amount_minor: int,
        currency: str,
    ) -> LpoResult:
        """Create an LPO (status ISSUED)."""
        lpo = LpoModel(
            lpo_number=lpo_number,
            quotation_id=quotation_id,
            purchase_request_id=purchase_request_id,
            supplier_id=supplier_id,
            amount_minor=amount_minor,
            currency=currency,
            status=LpoStatus.ISSUED.value,
        )
        self._session.add(lpo)
        await self._session.flush()
        return _to_result(lpo)

    async def update_from_entity(self, entity: LpoEntity) -> None:
        """Update persisted state from domain entity."""
        result = await self._session.execute(
            select(LpoModel).where(LpoModel.id == entity.id)
        )
        row = result.scalar_one_or_none()
        if row is not None:
            update_lpo_orm_from_entity(row, entity)
            await self._session.flush()
