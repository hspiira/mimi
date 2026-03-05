"""LPO number generator. Sequence in DB; format from domain LpoNumber."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.value_objects.lpo_number import LpoNumber
from app.infrastructure.persistence.models.lpo import LpoSequence
from app.shared.utils.datetime import utc_now


class LpoNumberGenerator:
    """Generates unique LPO numbers. Format defined by LpoNumber in domain."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def generate(self) -> str:
        """Generate next LPO number for current year. Uses row lock for sequence."""
        year = utc_now().year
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
        return str(LpoNumber.format(year, n))
