"""Asset category repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.asset_category import (
    AssetCategoryCreate,
    AssetCategoryResult,
    AssetCategoryUpdate,
)
from app.infrastructure.persistence.models.asset_category import AssetCategory


def _to_result(c: AssetCategory) -> AssetCategoryResult:
    return AssetCategoryResult(
        id=c.id,
        code=c.code,
        name=c.name,
        description=c.description,
        parent_id=c.parent_id,
        asset_type=c.asset_type,
        is_taggable=c.is_taggable,
        requires_serial=c.requires_serial,
        default_depreciation_method=c.default_depreciation_method,
        default_useful_life_years=float(c.default_useful_life_years)
        if c.default_useful_life_years is not None
        else None,
        created_at=c.created_at,
        updated_at=c.updated_at,
    )


class AssetCategoryRepository:
    """Implements IAssetCategoryRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> AssetCategoryResult | None:
        result = await self._session.execute(
            select(AssetCategory).where(AssetCategory.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self) -> list[AssetCategoryResult]:
        result = await self._session.execute(
            select(AssetCategory).order_by(AssetCategory.name)
        )
        return [_to_result(c) for c in result.scalars().all()]

    async def create(self, data: AssetCategoryCreate) -> AssetCategoryResult:
        cat = AssetCategory(
            code=data.code.strip(),
            name=data.name.strip(),
            description=data.description.strip() if data.description else None,
            parent_id=data.parent_id,
            asset_type=data.asset_type,
            is_taggable=data.is_taggable,
            requires_serial=data.requires_serial,
            default_depreciation_method=data.default_depreciation_method,
            default_useful_life_years=data.default_useful_life_years,
        )
        self._session.add(cat)
        await self._session.flush()
        return _to_result(cat)

    async def update(
        self, id: str, data: AssetCategoryUpdate
    ) -> AssetCategoryResult | None:
        result = await self._session.execute(
            select(AssetCategory).where(AssetCategory.id == id)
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
        if data.asset_type is not None:
            row.asset_type = data.asset_type
        if data.is_taggable is not None:
            row.is_taggable = data.is_taggable
        if data.requires_serial is not None:
            row.requires_serial = data.requires_serial
        if data.default_depreciation_method is not None:
            row.default_depreciation_method = data.default_depreciation_method
        if data.default_useful_life_years is not None:
            row.default_useful_life_years = data.default_useful_life_years
        await self._session.flush()
        return _to_result(row)
