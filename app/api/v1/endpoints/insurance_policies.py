"""Insurance policy API."""

from decimal import Decimal
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_insurance_policy_asset_use_case,
    get_create_insurance_policy_endorsement_use_case,
    get_create_insurance_policy_use_case,
    get_get_insurance_policy_use_case,
    get_list_insurance_policies_use_case,
    get_list_insurance_policy_assets_use_case,
    get_list_insurance_policy_endorsements_use_case,
    get_update_insurance_policy_use_case,
)
from app.application.dtos.insurance import (
    InsurancePolicyAssetCreate as InsurancePolicyAssetCreateDTO,
    InsurancePolicyCreate as InsurancePolicyCreateDTO,
    InsurancePolicyUpdate as InsurancePolicyUpdateDTO,
    InsuranceEndorsementCreate as InsuranceEndorsementCreateDTO,
)
from app.application.use_cases.insurance_policy import (
    CreateInsurancePolicyAssetUseCase,
    CreateInsurancePolicyEndorsementUseCase,
    CreateInsurancePolicyUseCase,
    GetInsurancePolicyUseCase,
    ListInsurancePoliciesUseCase,
    ListInsurancePolicyAssetsUseCase,
    ListInsurancePolicyEndorsementsUseCase,
    UpdateInsurancePolicyUseCase,
)
from app.schemas.insurance import (
    InsurancePolicyAssetCreate,
    InsurancePolicyAssetResponse,
    InsurancePolicyCreate,
    InsurancePolicyResponse,
    InsurancePolicyUpdate,
    InsuranceEndorsementCreate,
    InsuranceEndorsementResponse,
)

router = APIRouter()


def _policy_to_response(dto) -> InsurancePolicyResponse:
    return InsurancePolicyResponse(
        id=dto.id,
        policy_number=dto.policy_number,
        insurer_vendor_id=dto.insurer_vendor_id,
        policy_type=dto.policy_type,
        start_date=dto.start_date,
        end_date=dto.end_date,
        total_sum_insured_amount=(
            float(dto.total_sum_insured_amount)
            if dto.total_sum_insured_amount is not None
            else None
        ),
        total_sum_insured_currency=dto.total_sum_insured_currency,
        premium_amount=(
            float(dto.premium_amount) if dto.premium_amount is not None else None
        ),
        premium_currency=dto.premium_currency,
        deductible_amount=(
            float(dto.deductible_amount)
            if dto.deductible_amount is not None
            else None
        ),
        status=dto.status,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def _asset_to_response(dto) -> InsurancePolicyAssetResponse:
    return InsurancePolicyAssetResponse(
        id=dto.id,
        insurance_policy_id=dto.insurance_policy_id,
        asset_id=dto.asset_id,
        asset_category_id=dto.asset_category_id,
        sum_insured_amount=(
            float(dto.sum_insured_amount)
            if dto.sum_insured_amount is not None
            else None
        ),
        sum_insured_currency=dto.sum_insured_currency,
        created_at=dto.created_at,
    )


def _endorsement_to_response(dto) -> InsuranceEndorsementResponse:
    return InsuranceEndorsementResponse(
        id=dto.id,
        insurance_policy_id=dto.insurance_policy_id,
        endorsement_number=dto.endorsement_number,
        effective_date=dto.effective_date,
        description=dto.description,
        change_type=dto.change_type,
        created_at=dto.created_at,
        created_by=dto.created_by,
    )


@router.get("", response_model=list[InsurancePolicyResponse])
async def list_insurance_policies(
    use_case: Annotated[
        ListInsurancePoliciesUseCase, Depends(get_list_insurance_policies_use_case)
    ],
    insurer_vendor_id: str | None = Query(None),
    status: str | None = Query(None),
):
    dtos = await use_case.execute(
        insurer_vendor_id=insurer_vendor_id,
        status=status,
    )
    return [_policy_to_response(d) for d in dtos]


@router.post("", response_model=InsurancePolicyResponse, status_code=201)
async def create_insurance_policy(
    body: InsurancePolicyCreate,
    use_case: Annotated[
        CreateInsurancePolicyUseCase, Depends(get_create_insurance_policy_use_case)
    ],
):
    dto = await use_case.execute(
        InsurancePolicyCreateDTO(
            policy_number=body.policy_number,
            insurer_vendor_id=body.insurer_vendor_id,
            policy_type=body.policy_type,
            start_date=body.start_date,
            end_date=body.end_date,
            total_sum_insured_amount=(
                Decimal(str(body.total_sum_insured_amount))
                if body.total_sum_insured_amount is not None
                else None
            ),
            total_sum_insured_currency=body.total_sum_insured_currency,
            premium_amount=(
                Decimal(str(body.premium_amount))
                if body.premium_amount is not None
                else None
            ),
            premium_currency=body.premium_currency,
            deductible_amount=(
                Decimal(str(body.deductible_amount))
                if body.deductible_amount is not None
                else None
            ),
            status=body.status,
            notes=body.notes,
        )
    )
    return _policy_to_response(dto)


@router.get("/{policy_id}", response_model=InsurancePolicyResponse)
async def get_insurance_policy(
    policy_id: str,
    use_case: Annotated[
        GetInsurancePolicyUseCase, Depends(get_get_insurance_policy_use_case)
    ],
):
    dto = await use_case.execute(policy_id)
    return _policy_to_response(dto)


@router.patch("/{policy_id}", response_model=InsurancePolicyResponse)
async def update_insurance_policy(
    policy_id: str,
    body: InsurancePolicyUpdate,
    use_case: Annotated[
        UpdateInsurancePolicyUseCase, Depends(get_update_insurance_policy_use_case)
    ],
):
    dto = await use_case.execute(
        policy_id,
        InsurancePolicyUpdateDTO(
            status=body.status,
            total_sum_insured_amount=(
                Decimal(str(body.total_sum_insured_amount))
                if body.total_sum_insured_amount is not None
                else None
            ),
            total_sum_insured_currency=body.total_sum_insured_currency,
            premium_amount=(
                Decimal(str(body.premium_amount))
                if body.premium_amount is not None
                else None
            ),
            premium_currency=body.premium_currency,
            deductible_amount=(
                Decimal(str(body.deductible_amount))
                if body.deductible_amount is not None
                else None
            ),
            notes=body.notes,
        ),
    )
    return _policy_to_response(dto)


# ----- Policy assets (nested under policy) -----


@router.get(
    "/{policy_id}/assets",
    response_model=list[InsurancePolicyAssetResponse],
)
async def list_insurance_policy_assets(
    policy_id: str,
    use_case: Annotated[
        ListInsurancePolicyAssetsUseCase,
        Depends(get_list_insurance_policy_assets_use_case),
    ],
):
    dtos = await use_case.execute(policy_id)
    return [_asset_to_response(d) for d in dtos]


@router.post(
    "/{policy_id}/assets",
    response_model=InsurancePolicyAssetResponse,
    status_code=201,
)
async def create_insurance_policy_asset(
    policy_id: str,
    body: InsurancePolicyAssetCreate,
    use_case: Annotated[
        CreateInsurancePolicyAssetUseCase,
        Depends(get_create_insurance_policy_asset_use_case),
    ],
):
    dto = await use_case.execute(
        InsurancePolicyAssetCreateDTO(
            insurance_policy_id=policy_id,
            asset_id=body.asset_id,
            asset_category_id=body.asset_category_id,
            sum_insured_amount=(
                Decimal(str(body.sum_insured_amount))
                if body.sum_insured_amount is not None
                else None
            ),
            sum_insured_currency=body.sum_insured_currency,
        )
    )
    return _asset_to_response(dto)


# ----- Policy endorsements (nested under policy) -----


@router.get(
    "/{policy_id}/endorsements",
    response_model=list[InsuranceEndorsementResponse],
)
async def list_insurance_policy_endorsements(
    policy_id: str,
    use_case: Annotated[
        ListInsurancePolicyEndorsementsUseCase,
        Depends(get_list_insurance_policy_endorsements_use_case),
    ],
):
    dtos = await use_case.execute(policy_id)
    return [_endorsement_to_response(d) for d in dtos]


@router.post(
    "/{policy_id}/endorsements",
    response_model=InsuranceEndorsementResponse,
    status_code=201,
)
async def create_insurance_policy_endorsement(
    policy_id: str,
    body: InsuranceEndorsementCreate,
    use_case: Annotated[
        CreateInsurancePolicyEndorsementUseCase,
        Depends(get_create_insurance_policy_endorsement_use_case),
    ],
):
    dto = await use_case.execute(
        InsuranceEndorsementCreateDTO(
            insurance_policy_id=policy_id,
            endorsement_number=body.endorsement_number,
            effective_date=body.effective_date,
            description=body.description,
            change_type=body.change_type,
        )
    )
    return _endorsement_to_response(dto)
