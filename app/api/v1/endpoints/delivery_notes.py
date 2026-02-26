"""Delivery note API: thin routes delegating to use cases."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_delivery_note_use_case,
    get_delivery_note_repository,
    get_list_delivery_notes_by_lpo_use_case,
)
from app.application.dtos.delivery_note import (
    DeliveryNoteCreate as CreateDTO,
    DeliveryNoteResult,
)
from app.application.use_cases.delivery_note import (
    CreateDeliveryNoteUseCase,
    ListDeliveryNotesByLpoUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.delivery_note_repo import (
    DeliveryNoteRepository,
)
from app.schemas.delivery_note import DeliveryNoteCreate, DeliveryNoteResponse

router = APIRouter()


def _to_response(dto: DeliveryNoteResult) -> DeliveryNoteResponse:
    """Map DTO to response schema."""
    return DeliveryNoteResponse(
        id=dto.id,
        lpo_id=dto.lpo_id,
        amount_minor=dto.amount_minor,
        currency=dto.currency,
        status=dto.status,
        delivered_at=dto.delivered_at,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[DeliveryNoteResponse])
async def list_delivery_notes(
    lpo_id: str,
    use_case: Annotated[
        ListDeliveryNotesByLpoUseCase,
        Depends(get_list_delivery_notes_by_lpo_use_case),
    ],
) -> list[DeliveryNoteResponse]:
    """List delivery notes for an LPO (query param lpo_id)."""
    dtos = await use_case.execute(lpo_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=DeliveryNoteResponse, status_code=201)
async def create_delivery_note(
    body: DeliveryNoteCreate,
    use_case: Annotated[
        CreateDeliveryNoteUseCase,
        Depends(get_create_delivery_note_use_case),
    ],
) -> DeliveryNoteResponse:
    """Create a delivery note (total delivered cannot exceed LPO amount)."""
    dto = await use_case.execute(
        CreateDTO(
            lpo_id=body.lpo_id,
            amount_minor=body.amount_minor,
            currency=body.currency,
        )
    )
    return _to_response(dto)


@router.get("/{delivery_note_id}", response_model=DeliveryNoteResponse)
async def get_delivery_note(
    delivery_note_id: str,
    repo: Annotated[
        DeliveryNoteRepository,
        Depends(get_delivery_note_repository),
    ],
) -> DeliveryNoteResponse:
    """Get a delivery note by id."""
    dto = await repo.get_by_id(delivery_note_id)
    if dto is None:
        raise ResourceNotFoundException("delivery_note", delivery_note_id)
    return _to_response(dto)
