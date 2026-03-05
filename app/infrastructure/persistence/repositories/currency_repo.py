"""Currency repository implementation (read-only reference)."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.currency import CurrencyResult
from app.infrastructure.persistence.models.currency import Currency


def _to_result(c: Currency) -> CurrencyResult:
    return CurrencyResult(
        code=c.code,
        name=c.name,
        symbol=c.symbol,
        decimal_places=c.decimal_places,
        is_active=c.is_active,
    )


class CurrencyRepository:
    """Implements ICurrencyRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list(self) -> list[CurrencyResult]:
        result = await self._session.execute(
            select(Currency).where(Currency.is_active == True).order_by(Currency.code)
        )
        return [_to_result(c) for c in result.scalars().all()]

    async def get_by_code(self, code: str) -> CurrencyResult | None:
        result = await self._session.execute(
            select(Currency).where(Currency.code == code.upper())
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None
