"""LPO number generator. Single source of truth for format and sequence."""

from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.persistence.models.lpo import LpoSequence


class LpoNumberGenerator:
    """Generates unique LPO numbers: LPO-YYYY-NNNNN (e.g. LPO-2026-00001)."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def generate(self) -> str:
        """Generate next LPO number for current year. Uses row lock for sequence."""
        year = datetime.utcnow().year
        result = await self._session.execute(
            select(LpoSequence).where(LpoSequence.year == year).with_for_update()
        )
        row = result.scalar_one_or_none()
        if row is None:
            row = LpoSequence(year=year, next_value=1)
            self._session.add(row)
            await self._session.flush()
        n = row.next_value
        row.next_value = n + 1
        await self._session.flush()
        return f"LPO-{year}-{n:05d}"
