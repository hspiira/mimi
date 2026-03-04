"""Asset category API: thin routes delegating to use cases and repository."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_asset_category_repository,
    get_create_asset_category_use_case,
    get_list_asset_categories_use_case,
    get_update_asset_category_use_case,
)
from app.application.dtos.asset_category import (
    AssetCategoryCreate as AssetCategoryCreateDTO,
    AssetCategoryUpdate as AssetCategoryUpdateDTO,
)
from app.application.use_cases.asset_category import (
    CreateAssetCategoryUseCase,
    ListAssetCategoriesUseCase,
    UpdateAssetCategoryUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.asset_category_repo import (
    AssetCategoryRepository,
)
from app.schemas.asset_category import (
    AssetCategoryCreate,
    AssetCategoryResponse,
    AssetCategoryUpdate,
)

router = APIRouter()


def _to_response(dto):
    return AssetCategoryResponse(
        id=dto.id,
        code=dto.code,
        name=dto.name,
        description=dto.description,
        parent_id=dto.parent_id,
        asset_type=dto.asset_type,
        is_taggable=dto.is_taggable,
        requires_serial=dto.requires_serial,
        default_depreciation_method=dto.default_depreciation_method,
        default_useful_life_years=dto.default_useful_life_years,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[AssetCategoryResponse])
async def list_asset_categories(
    use_case: Annotated[
        ListAssetCategoriesUseCase, Depends(get_list_asset_categories_use_case)
    ],
) -> list[AssetCategoryResponse]:
    """List all asset categories."""
    dtos = await use_case.execute()
    return [_to_response(d) for d in dtos]


@router.post("", response_model=AssetCategoryResponse, status_code=201)
async def create_asset_category(
    body: AssetCategoryCreate,
    use_case: Annotated[
        CreateAssetCategoryUseCase, Depends(get_create_asset_category_use_case)
    ],
) -> AssetCategoryResponse:
    """Create an asset category. Code, name and asset_type required."""
    dto = await use_case.execute(
        AssetCategoryCreateDTO(
            code=body.code,
            name=body.name,
            description=body.description,
            parent_id=body.parent_id,
            asset_type=body.asset_type,
            is_taggable=body.is_taggable,
            requires_serial=body.requires_serial,
            default_depreciation_method=body.default_depreciation_method,
            default_useful_life_years=body.default_useful_life_years,
        )
    )
    return _to_response(dto)


@router.get("/{asset_category_id}", response_model=AssetCategoryResponse)
async def get_asset_category(
    asset_category_id: str,
    repo: Annotated[
        AssetCategoryRepository, Depends(get_asset_category_repository)
    ],
) -> AssetCategoryResponse:
    """Get an asset category by id."""
    dto = await repo.get_by_id(asset_category_id)
    if dto is None:
        raise ResourceNotFoundException("asset_category", asset_category_id)
    return _to_response(dto)


@router.patch("/{asset_category_id}", response_model=AssetCategoryResponse)
async def update_asset_category(
    asset_category_id: str,
    body: AssetCategoryUpdate,
    use_case: Annotated[
        UpdateAssetCategoryUseCase, Depends(get_update_asset_category_use_case)
    ],
) -> AssetCategoryResponse:
    """Update an asset category. Only provided fields are updated."""
    dto = await use_case.execute(
        asset_category_id,
        AssetCategoryUpdateDTO(
            code=body.code,
            name=body.name,
            description=body.description,
            parent_id=body.parent_id,
            asset_type=body.asset_type,
            is_taggable=body.is_taggable,
            requires_serial=body.requires_serial,
            default_depreciation_method=body.default_depreciation_method,
            default_useful_life_years=body.default_useful_life_years,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("asset_category", asset_category_id)
    return _to_response(dto)
