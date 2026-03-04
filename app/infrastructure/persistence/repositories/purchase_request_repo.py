"""Purchase request repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.purchase_request import (
    PurchaseRequestCreate,
    PurchaseRequestResult,
)
from app.domain.entities.purchase_request import PurchaseRequest as PurchaseRequestEntity
from app.domain.enums import PurchaseRequestStatus
from app.infrastructure.persistence.mappers.purchase_request_mapper import (
    purchase_request_to_entity,
    update_purchase_request_orm_from_entity,
)
from app.infrastructure.persistence.models.purchase_request import (
    PurchaseRequest as PurchaseRequestModel,
)


def _to_result(p: PurchaseRequestModel) -> PurchaseRequestResult:
    """Map ORM to DTO."""
    return PurchaseRequestResult(
        id=p.id,
        status=PurchaseRequestStatus(p.status),
        requester_ref=p.requester_ref,
        description=p.description,
        created_at=p.created_at,
        updated_at=p.updated_at,
    )


class PurchaseRequestRepository:
    """Implements IPurchaseRequestRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> PurchaseRequestResult | None:
        """Return purchase request by id or None."""
        result = await self._session.execute(
            select(PurchaseRequestModel).where(PurchaseRequestModel.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def get_entity_by_id(self, id: str) -> PurchaseRequestEntity | None:
        """Return purchase request as domain entity or None."""
        result = await self._session.execute(
            select(PurchaseRequestModel).where(PurchaseRequestModel.id == id)
        )
        row = result.scalar_one_or_none()
        return purchase_request_to_entity(row) if row else None

    async def list(self) -> list[PurchaseRequestResult]:
        """Return all purchase requests."""
        result = await self._session.execute(
            select(PurchaseRequestModel).order_by(PurchaseRequestModel.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(p) for p in rows]

    async def create(self, data: PurchaseRequestCreate) -> PurchaseRequestResult:
        """Create a purchase request (status DRAFT)."""
        pr = PurchaseRequestModel(
            status=PurchaseRequestStatus.DRAFT.value,
            requester_ref=data.requester_ref,
            description=data.description,
        )
        self._session.add(pr)
        await self._session.flush()
        return _to_result(pr)

    async def update_status(
        self, id: str, new_status: PurchaseRequestStatus
    ) -> PurchaseRequestResult | None:
        """Update status; return updated result or None if not found."""
        result = await self._session.execute(
            select(PurchaseRequestModel).where(PurchaseRequestModel.id == id)
        )
        pr = result.scalar_one_or_none()
        if pr is None:
            return None
        pr.status = new_status.value
        await self._session.flush()
        return _to_result(pr)

    async def update_from_entity(self, entity: PurchaseRequestEntity) -> None:
        """Update persisted state from domain entity (e.g. after transition)."""
        result = await self._session.execute(
            select(PurchaseRequestModel).where(PurchaseRequestModel.id == entity.id)
        )
        pr = result.scalar_one_or_none()
        if pr is not None:
            update_purchase_request_orm_from_entity(pr, entity)
            await self._session.flush()
