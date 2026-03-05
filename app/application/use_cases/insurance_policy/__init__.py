"""Insurance policy use cases."""

from app.application.use_cases.insurance_policy.create_policy import (
    CreateInsurancePolicyUseCase,
)
from app.application.use_cases.insurance_policy.create_policy_asset import (
    CreateInsurancePolicyAssetUseCase,
)
from app.application.use_cases.insurance_policy.create_policy_endorsement import (
    CreateInsurancePolicyEndorsementUseCase,
)
from app.application.use_cases.insurance_policy.get_policy import (
    GetInsurancePolicyUseCase,
)
from app.application.use_cases.insurance_policy.list_policies import (
    ListInsurancePoliciesUseCase,
)
from app.application.use_cases.insurance_policy.list_policy_assets import (
    ListInsurancePolicyAssetsUseCase,
)
from app.application.use_cases.insurance_policy.list_policy_endorsements import (
    ListInsurancePolicyEndorsementsUseCase,
)
from app.application.use_cases.insurance_policy.update_policy import (
    UpdateInsurancePolicyUseCase,
)

__all__ = [
    "CreateInsurancePolicyUseCase",
    "CreateInsurancePolicyAssetUseCase",
    "CreateInsurancePolicyEndorsementUseCase",
    "GetInsurancePolicyUseCase",
    "ListInsurancePoliciesUseCase",
    "ListInsurancePolicyAssetsUseCase",
    "ListInsurancePolicyEndorsementsUseCase",
    "UpdateInsurancePolicyUseCase",
]
