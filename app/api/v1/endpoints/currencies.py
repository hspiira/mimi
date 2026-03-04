"""Currency API: read-only reference data."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import get_list_currencies_use_case
from app.application.use_cases.currency import ListCurrenciesUseCase
from app.schemas.currency import CurrencyResponse

router = APIRouter()


def _to_response(dto):
    return CurrencyResponse(
        code=dto.code,
        name=dto.name,
        symbol=dto.symbol,
        decimal_places=dto.decimal_places,
        is_active=dto.is_active,
    )


@router.get("", response_model=list[CurrencyResponse])
async def list_currencies(
    use_case: Annotated[ListCurrenciesUseCase, Depends(get_list_currencies_use_case)],
) -> list[CurrencyResponse]:
    """List all active currencies (reference data)."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]
