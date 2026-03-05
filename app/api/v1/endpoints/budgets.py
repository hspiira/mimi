"""Budget API: thin routes delegating to use cases."""

from typing import Annotated

from fastapi import APIRouter, Depends

from decimal import Decimal

from app.api.v1.dependencies import (
    get_budget_repository,
    get_budget_reservation_repository,
    get_create_budget_consumption_use_case,
    get_create_budget_reservation_use_case,
    get_create_budget_use_case,
    get_list_budget_consumptions_by_budget_use_case,
    get_list_budget_reservations_by_budget_use_case,
    get_list_budgets_use_case,
)
from app.application.dtos.budget import (
    BudgetConsumptionCreate as BudgetConsumptionCreateDTO,
    BudgetCreate as BudgetCreateDTO,
    BudgetReservationCreate as ReservationCreateDTO,
    BudgetResult,
    BudgetReservationResult,
)
from app.application.use_cases.budget import (
    CreateBudgetConsumptionUseCase,
    CreateBudgetReservationUseCase,
    CreateBudgetUseCase,
    ListBudgetConsumptionsByBudgetUseCase,
    ListBudgetReservationsByBudgetUseCase,
    ListBudgetsUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.budget_repo import (
    BudgetRepository,
    BudgetReservationRepository,
)
from app.schemas.budget import (
    BudgetConsumptionCreate,
    BudgetConsumptionResponse,
    BudgetCreate,
    BudgetReservationCreate,
    BudgetResponse,
    BudgetReservationResponse,
)

router = APIRouter()


def _budget_to_response(dto: BudgetResult) -> BudgetResponse:
    return BudgetResponse(
        id=dto.id,
        name=dto.name,
        amount_minor=dto.amount_minor,
        currency=dto.currency,
        status=dto.status,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def _reservation_to_response(dto: BudgetReservationResult) -> BudgetReservationResponse:
    return BudgetReservationResponse(
        id=dto.id,
        budget_id=dto.budget_id,
        lpo_id=dto.lpo_id,
        amount_minor=dto.amount_minor,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[BudgetResponse])
async def list_budgets(
    use_case: Annotated[ListBudgetsUseCase, Depends(get_list_budgets_use_case)],
) -> list[BudgetResponse]:
    """List all budgets."""
    dtos = await use_case.execute()
    return [_budget_to_response(d) for d in dtos]


@router.post("", response_model=BudgetResponse, status_code=201)
async def create_budget(
    body: BudgetCreate,
    use_case: Annotated[CreateBudgetUseCase, Depends(get_create_budget_use_case)],
) -> BudgetResponse:
    """Create a budget (status ACTIVE)."""
    dto = await use_case.execute(
        BudgetCreateDTO(
            name=body.name,
            amount_minor=body.amount_minor,
            currency=body.currency,
        )
    )
    return _budget_to_response(dto)


# More specific routes first so "/reservations" is not captured by "{budget_id}"
@router.get("/reservations/{reservation_id}", response_model=BudgetReservationResponse)
async def get_budget_reservation(
    reservation_id: str,
    repo: Annotated[
        BudgetReservationRepository,
        Depends(get_budget_reservation_repository),
    ],
) -> BudgetReservationResponse:
    """Get a budget reservation by id."""
    dto = await repo.get_by_id(reservation_id)
    if dto is None:
        raise ResourceNotFoundException("budget_reservation", reservation_id)
    return _reservation_to_response(dto)


@router.post("/reservations", response_model=BudgetReservationResponse, status_code=201)
async def create_budget_reservation(
    body: BudgetReservationCreate,
    use_case: Annotated[
        CreateBudgetReservationUseCase,
        Depends(get_create_budget_reservation_use_case),
    ],
) -> BudgetReservationResponse:
    """Create a budget reservation (links budget to LPO; enforces limits)."""
    dto = await use_case.execute(
        ReservationCreateDTO(
            budget_id=body.budget_id,
            lpo_id=body.lpo_id,
            amount_minor=body.amount_minor,
        )
    )
    return _reservation_to_response(dto)


@router.get("/{budget_id}/reservations", response_model=list[BudgetReservationResponse])
async def list_budget_reservations(
    budget_id: str,
    use_case: Annotated[
        ListBudgetReservationsByBudgetUseCase,
        Depends(get_list_budget_reservations_by_budget_use_case),
    ],
) -> list[BudgetReservationResponse]:
    """List reservations for a budget."""
    dtos = await use_case.execute(budget_id)
    return [_reservation_to_response(d) for d in dtos]


def _consumption_to_response(dto) -> BudgetConsumptionResponse:
    return BudgetConsumptionResponse(
        id=dto.id,
        budget_id=dto.budget_id,
        consumable_type=dto.consumable_type,
        consumable_id=dto.consumable_id,
        amount=float(dto.amount),
        currency=dto.currency,
        consumed_at=dto.consumed_at,
        description=dto.description,
        created_at=dto.created_at,
        created_by=dto.created_by,
    )


@router.get(
    "/{budget_id}/consumption",
    response_model=list[BudgetConsumptionResponse],
)
async def list_budget_consumption(
    budget_id: str,
    use_case: Annotated[
        ListBudgetConsumptionsByBudgetUseCase,
        Depends(get_list_budget_consumptions_by_budget_use_case),
    ],
) -> list[BudgetConsumptionResponse]:
    """List consumption records for a budget."""
    dtos = await use_case.execute(budget_id)
    return [_consumption_to_response(d) for d in dtos]


@router.post(
    "/{budget_id}/consumption",
    response_model=BudgetConsumptionResponse,
    status_code=201,
)
async def create_budget_consumption(
    budget_id: str,
    body: BudgetConsumptionCreate,
    use_case: Annotated[
        CreateBudgetConsumptionUseCase,
        Depends(get_create_budget_consumption_use_case),
    ],
) -> BudgetConsumptionResponse:
    """Record budget consumption (PO, invoice, repair, etc.)."""
    dto = await use_case.execute(
        BudgetConsumptionCreateDTO(
            budget_id=budget_id,
            consumable_type=body.consumable_type,
            consumable_id=body.consumable_id,
            amount=Decimal(str(body.amount)),
            currency=body.currency,
            description=body.description,
        )
    )
    return _consumption_to_response(dto)


@router.get("/{budget_id}", response_model=BudgetResponse)
async def get_budget(
    budget_id: str,
    repo: Annotated[BudgetRepository, Depends(get_budget_repository)],
) -> BudgetResponse:
    """Get a budget by id."""
    dto = await repo.get_by_id(budget_id)
    if dto is None:
        raise ResourceNotFoundException("budget", budget_id)
    return _budget_to_response(dto)
