"""Tag scheme repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.tag_scheme import (
    TagSchemeCreate,
    TagSchemeResult,
    TagSchemeUpdate,
)
from app.infrastructure.persistence.models.tag_scheme import TagScheme


def _to_result(t: TagScheme) -> TagSchemeResult:
    return TagSchemeResult(
        id=t.id,
        code=t.code,
        name=t.name,
        format_pattern=t.format_pattern,
        prefix=t.prefix,
        length_min=t.length_min,
        length_max=t.length_max,
        is_active=t.is_active,
        created_at=t.created_at,
        updated_at=t.updated_at,
    )


class TagSchemeRepository:
    """Implements ITagSchemeRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> TagSchemeResult | None:
        result = await self._session.execute(
            select(TagScheme).where(TagScheme.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self) -> list[TagSchemeResult]:
        result = await self._session.execute(
            select(TagScheme).order_by(TagScheme.name)
        )
        return [_to_result(t) for t in result.scalars().all()]

    async def create(self, data: TagSchemeCreate) -> TagSchemeResult:
        ts = TagScheme(
            code=data.code.strip(),
            name=data.name.strip(),
            format_pattern=data.format_pattern.strip() if data.format_pattern else None,
            prefix=data.prefix.strip() if data.prefix else None,
            length_min=data.length_min,
            length_max=data.length_max,
            is_active=data.is_active,
        )
        self._session.add(ts)
        await self._session.flush()
        return _to_result(ts)

    async def update(self, id: str, data: TagSchemeUpdate) -> TagSchemeResult | None:
        result = await self._session.execute(
            select(TagScheme).where(TagScheme.id == id)
        )
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.code is not None:
            row.code = data.code.strip()
        if data.name is not None:
            row.name = data.name.strip()
        if data.format_pattern is not None:
            row.format_pattern = data.format_pattern.strip() or None
        if data.prefix is not None:
            row.prefix = data.prefix.strip() or None
        if data.length_min is not None:
            row.length_min = data.length_min
        if data.length_max is not None:
            row.length_max = data.length_max
        if data.is_active is not None:
            row.is_active = data.is_active
        await self._session.flush()
        return _to_result(row)
