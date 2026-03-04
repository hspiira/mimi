"""Tag scheme API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_create_tag_scheme_use_case,
    get_list_tag_schemes_use_case,
    get_tag_scheme_repository,
    get_update_tag_scheme_use_case,
)
from app.application.dtos.tag_scheme import (
    TagSchemeCreate as TagSchemeCreateDTO,
    TagSchemeUpdate as TagSchemeUpdateDTO,
)
from app.application.use_cases.tag_scheme import (
    CreateTagSchemeUseCase,
    ListTagSchemesUseCase,
    UpdateTagSchemeUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.tag_scheme_repo import (
    TagSchemeRepository,
)
from app.schemas.tag_scheme import TagSchemeCreate, TagSchemeResponse, TagSchemeUpdate

router = APIRouter()


def _to_response(dto):
    return TagSchemeResponse(
        id=dto.id,
        code=dto.code,
        name=dto.name,
        format_pattern=dto.format_pattern,
        prefix=dto.prefix,
        length_min=dto.length_min,
        length_max=dto.length_max,
        is_active=dto.is_active,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[TagSchemeResponse])
async def list_tag_schemes(
    use_case: Annotated[ListTagSchemesUseCase, Depends(get_list_tag_schemes_use_case)],
) -> list[TagSchemeResponse]:
    """List all tag schemes."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=TagSchemeResponse, status_code=201)
async def create_tag_scheme(
    body: TagSchemeCreate,
    use_case: Annotated[
        CreateTagSchemeUseCase, Depends(get_create_tag_scheme_use_case)
    ],
) -> TagSchemeResponse:
    """Create a tag scheme. Code and name required."""
    dto = await use_case.execute(
        TagSchemeCreateDTO(
            code=body.code,
            name=body.name,
            format_pattern=body.format_pattern,
            prefix=body.prefix,
            length_min=body.length_min,
            length_max=body.length_max,
            is_active=body.is_active,
        )
    )
    return _to_response(dto)


@router.get("/{tag_scheme_id}", response_model=TagSchemeResponse)
async def get_tag_scheme(
    tag_scheme_id: str,
    repo: Annotated[TagSchemeRepository, Depends(get_tag_scheme_repository)],
) -> TagSchemeResponse:
    """Get a tag scheme by id."""
    dto = await repo.get_by_id(tag_scheme_id)
    if dto is None:
        raise ResourceNotFoundException("tag_scheme", tag_scheme_id)
    return _to_response(dto)


@router.patch("/{tag_scheme_id}", response_model=TagSchemeResponse)
async def update_tag_scheme(
    tag_scheme_id: str,
    body: TagSchemeUpdate,
    use_case: Annotated[
        UpdateTagSchemeUseCase, Depends(get_update_tag_scheme_use_case)
    ],
) -> TagSchemeResponse:
    """Update a tag scheme. Only provided fields are updated."""
    dto = await use_case.execute(
        tag_scheme_id,
        TagSchemeUpdateDTO(
            code=body.code,
            name=body.name,
            format_pattern=body.format_pattern,
            prefix=body.prefix,
            length_min=body.length_min,
            length_max=body.length_max,
            is_active=body.is_active,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("tag_scheme", tag_scheme_id)
    return _to_response(dto)
