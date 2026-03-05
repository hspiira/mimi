"""Asset use cases."""

from app.application.use_cases.asset.create_asset import CreateAssetUseCase
from app.application.use_cases.asset.create_asset_depreciation_schedule import (
    CreateAssetDepreciationScheduleUseCase,
)
from app.application.use_cases.asset.create_asset_valuation_history import (
    CreateAssetValuationHistoryUseCase,
)
from app.application.use_cases.asset.list_asset_assignment_history import (
    ListAssetAssignmentHistoryUseCase,
)
from app.application.use_cases.asset.list_asset_depreciation_schedule import (
    ListAssetDepreciationScheduleUseCase,
)
from app.application.use_cases.asset.list_asset_status_history import (
    ListAssetStatusHistoryUseCase,
)
from app.application.use_cases.asset.list_asset_valuation_history import (
    ListAssetValuationHistoryUseCase,
)
from app.application.use_cases.asset.list_assets import ListAssetsUseCase
from app.application.use_cases.asset.update_asset import UpdateAssetUseCase

__all__ = [
    "CreateAssetDepreciationScheduleUseCase",
    "CreateAssetUseCase",
    "CreateAssetValuationHistoryUseCase",
    "ListAssetAssignmentHistoryUseCase",
    "ListAssetDepreciationScheduleUseCase",
    "ListAssetStatusHistoryUseCase",
    "ListAssetValuationHistoryUseCase",
    "ListAssetsUseCase",
    "UpdateAssetUseCase",
]
