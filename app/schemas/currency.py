"""Response schemas for currency API (read-only reference)."""

from pydantic import BaseModel, ConfigDict


class CurrencyResponse(BaseModel):
    """Response body for a currency."""

    model_config = ConfigDict(from_attributes=True)

    code: str
    name: str
    symbol: str | None
    decimal_places: int
    is_active: bool
