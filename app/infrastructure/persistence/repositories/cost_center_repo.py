"""Cost center repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.cost_center import (
    CostCenterCreate,
    CostCenterResult,
    CostCenterUpdate,
)
from app.infrastructure.persistence.models.cost_center import CostCenter


def _to_result(c: CostCenter) -> CostCenterResult:
    return CostCenterResult(
        id=c.id,
        code=c.code,
        name=c.name,
        description=c.description,
        parent_id=c.parent_id,
        branch_id=c.branch_id,
        is_active=c.is_active,
        gl_code=c.gl_code,
        created_at=c.created_at,
        updated_at=c.updated_at,
    )


class CostCenterRepository:
    """Implements ICostCenterRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> CostCenterResult | None:
        result = await self._session.execute(
            select(CostCenter).where(CostCenter.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self) -> list[CostCenterResult]:
        result = await self._session.execute(
            select(CostCenter).order_by(CostCenter.name)
        )
        return [_to_result(c) for c in result.scalars().all()]

    async def create(self, data: CostCenterCreate) -> CostCenterResult:
        cc = CostCenter(
            code=data.code.strip(),
            name=data.name.strip(),
            description=data.description.strip() if data.description else None,
            parent_id=data.parent_id,
            branch_id=data.branch_id,
            is_active=data.is_active,
            gl_code=data.gl_code.strip() if data.gl_code else None,
        )
        self._session.add(cc)
        await self._session.flush()
        return _to_result(cc)

    async def update(self, id: str, data: CostCenterUpdate) -> CostCenterResult | None:
        result = await self._session.execute(
            select(CostCenter).where(CostCenter.id == id)
        )
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.code is not None:
            row.code = data.code.strip()
        if data.name is not None:
            row.name = data.name.strip()
        if data.description is not None:
            row.description = data.description.strip() or None
        if data.parent_id is not None:
            row.parent_id = data.parent_id
        if data.branch_id is not None:
            row.branch_id = data.branch_id
        if data.is_active is not None:
            row.is_active = data.is_active
        if data.gl_code is not None:
            row.gl_code = data.gl_code.strip() or None
        await self._session.flush()
        return _to_result(row)
