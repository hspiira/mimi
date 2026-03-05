"""List currencies use case."""

from app.application.dtos.currency import CurrencyResult
from app.application.interfaces.repositories import ICurrencyRepository


class ListCurrenciesUseCase:
    """Lists active currencies (reference data)."""

    def __init__(self, repo: ICurrencyRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[CurrencyResult]:
        """Return all active currencies."""
        return await self._repo.list()
