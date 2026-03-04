"""DTOs for currency (read-only reference)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CurrencyResult:
    """Currency read-model. Reference data."""

    code: str
    name: str
    symbol: str | None
    decimal_places: int
    is_active: bool
