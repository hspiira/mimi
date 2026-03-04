"""Branch repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.branch import BranchCreate, BranchResult, BranchUpdate
from app.infrastructure.persistence.models.branch import Branch


def _to_result(b: Branch) -> BranchResult:
    return BranchResult(
        id=b.id,
        code=b.code,
        name=b.name,
        short_name=b.short_name,
        address_line_1=b.address_line_1,
        address_line_2=b.address_line_2,
        city=b.city,
        state_region=b.state_region,
        postal_code=b.postal_code,
        country_iso=b.country_iso,
        timezone=b.timezone,
        is_active=b.is_active,
        cost_center_code=b.cost_center_code,
        gl_location_code=b.gl_location_code,
        created_at=b.created_at,
        updated_at=b.updated_at,
    )


class BranchRepository:
    """Implements IBranchRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> BranchResult | None:
        result = await self._session.execute(select(Branch).where(Branch.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self) -> list[BranchResult]:
        result = await self._session.execute(select(Branch).order_by(Branch.name))
        return [_to_result(b) for b in result.scalars().all()]

    async def create(self, data: BranchCreate) -> BranchResult:
        branch = Branch(
            code=data.code.strip(),
            name=data.name.strip(),
            short_name=data.short_name.strip() if data.short_name else None,
            address_line_1=data.address_line_1.strip() if data.address_line_1 else None,
            address_line_2=data.address_line_2.strip() if data.address_line_2 else None,
            city=data.city.strip() if data.city else None,
            state_region=data.state_region.strip() if data.state_region else None,
            postal_code=data.postal_code.strip() if data.postal_code else None,
            country_iso=data.country_iso.strip() if data.country_iso else None,
            timezone=data.timezone.strip() if data.timezone else None,
            is_active=data.is_active,
            cost_center_code=data.cost_center_code.strip() if data.cost_center_code else None,
            gl_location_code=data.gl_location_code.strip() if data.gl_location_code else None,
        )
        self._session.add(branch)
        await self._session.flush()
        return _to_result(branch)

    async def update(self, id: str, data: BranchUpdate) -> BranchResult | None:
        result = await self._session.execute(select(Branch).where(Branch.id == id))
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.code is not None:
            row.code = data.code.strip()
        if data.name is not None:
            row.name = data.name.strip()
        if data.short_name is not None:
            row.short_name = data.short_name.strip() or None
        if data.address_line_1 is not None:
            row.address_line_1 = data.address_line_1.strip() or None
        if data.address_line_2 is not None:
            row.address_line_2 = data.address_line_2.strip() or None
        if data.city is not None:
            row.city = data.city.strip() or None
        if data.state_region is not None:
            row.state_region = data.state_region.strip() or None
        if data.postal_code is not None:
            row.postal_code = data.postal_code.strip() or None
        if data.country_iso is not None:
            row.country_iso = data.country_iso.strip() or None
        if data.timezone is not None:
            row.timezone = data.timezone.strip() or None
        if data.is_active is not None:
            row.is_active = data.is_active
        if data.cost_center_code is not None:
            row.cost_center_code = data.cost_center_code.strip() or None
        if data.gl_location_code is not None:
            row.gl_location_code = data.gl_location_code.strip() or None
        await self._session.flush()
        return _to_result(row)
