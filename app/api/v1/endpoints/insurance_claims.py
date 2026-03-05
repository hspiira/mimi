"""Insurance claim API."""

from decimal import Decimal
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_insurance_claim_payout_use_case,
    get_create_insurance_claim_use_case,
    get_get_insurance_claim_use_case,
    get_list_insurance_claims_use_case,
    get_list_insurance_claim_payouts_use_case,
    get_update_insurance_claim_use_case,
)
from app.application.dtos.insurance import (
    InsuranceClaimCreate as InsuranceClaimCreateDTO,
    InsuranceClaimUpdate as InsuranceClaimUpdateDTO,
    InsuranceClaimPayoutCreate as InsuranceClaimPayoutCreateDTO,
)
from app.application.use_cases.insurance_claim import (
    CreateInsuranceClaimPayoutUseCase,
    CreateInsuranceClaimUseCase,
    GetInsuranceClaimUseCase,
    ListInsuranceClaimsUseCase,
    ListInsuranceClaimPayoutsUseCase,
    UpdateInsuranceClaimUseCase,
)
from app.schemas.insurance import (
    InsuranceClaimCreate,
    InsuranceClaimResponse,
    InsuranceClaimUpdate,
    InsuranceClaimPayoutCreate,
    InsuranceClaimPayoutResponse,
)

router = APIRouter()


def _claim_to_response(dto) -> InsuranceClaimResponse:
    return InsuranceClaimResponse(
        id=dto.id,
        claim_number=dto.claim_number,
        insurance_policy_id=dto.insurance_policy_id,
        asset_id=dto.asset_id,
        claim_type=dto.claim_type,
        incident_date=dto.incident_date,
        incident_description=dto.incident_description,
        reported_to_insurer_at=dto.reported_to_insurer_at,
        status=dto.status,
        claimed_amount=(
            float(dto.claimed_amount) if dto.claimed_amount is not None else None
        ),
        claimed_currency=dto.claimed_currency,
        approved_amount=(
            float(dto.approved_amount) if dto.approved_amount is not None else None
        ),
        paid_amount=(
            float(dto.paid_amount) if dto.paid_amount is not None else None
        ),
        rejection_reason=dto.rejection_reason,
        closed_at=dto.closed_at,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def _payout_to_response(dto) -> InsuranceClaimPayoutResponse:
    return InsuranceClaimPayoutResponse(
        id=dto.id,
        insurance_claim_id=dto.insurance_claim_id,
        payout_date=dto.payout_date,
        amount=float(dto.amount),
        currency=dto.currency,
        reference=dto.reference,
        payment_method=dto.payment_method,
        reconciled_at=dto.reconciled_at,
        created_at=dto.created_at,
        created_by=dto.created_by,
    )


@router.get("", response_model=list[InsuranceClaimResponse])
async def list_insurance_claims(
    use_case: Annotated[
        ListInsuranceClaimsUseCase, Depends(get_list_insurance_claims_use_case)
    ],
    insurance_policy_id: str | None = Query(None),
    status: str | None = Query(None),
):
    dtos = await use_case.execute(
        insurance_policy_id=insurance_policy_id,
        status=status,
    )
    return [_claim_to_response(d) for d in dtos]


@router.post("", response_model=InsuranceClaimResponse, status_code=201)
async def create_insurance_claim(
    body: InsuranceClaimCreate,
    use_case: Annotated[
        CreateInsuranceClaimUseCase, Depends(get_create_insurance_claim_use_case)
    ],
):
    dto = await use_case.execute(
        InsuranceClaimCreateDTO(
            claim_number=body.claim_number,
            insurance_policy_id=body.insurance_policy_id,
            claim_type=body.claim_type,
            asset_id=body.asset_id,
            incident_date=body.incident_date,
            incident_description=body.incident_description,
            reported_to_insurer_at=body.reported_to_insurer_at,
            status=body.status,
            claimed_amount=(
                Decimal(str(body.claimed_amount))
                if body.claimed_amount is not None
                else None
            ),
            claimed_currency=body.claimed_currency,
            notes=body.notes,
        )
    )
    return _claim_to_response(dto)


@router.get("/{claim_id}", response_model=InsuranceClaimResponse)
async def get_insurance_claim(
    claim_id: str,
    use_case: Annotated[
        GetInsuranceClaimUseCase, Depends(get_get_insurance_claim_use_case)
    ],
):
    dto = await use_case.execute(claim_id)
    return _claim_to_response(dto)


@router.patch("/{claim_id}", response_model=InsuranceClaimResponse)
async def update_insurance_claim(
    claim_id: str,
    body: InsuranceClaimUpdate,
    use_case: Annotated[
        UpdateInsuranceClaimUseCase, Depends(get_update_insurance_claim_use_case)
    ],
):
    dto = await use_case.execute(
        claim_id,
        InsuranceClaimUpdateDTO(
            status=body.status,
            approved_amount=(
                Decimal(str(body.approved_amount))
                if body.approved_amount is not None
                else None
            ),
            paid_amount=(
                Decimal(str(body.paid_amount))
                if body.paid_amount is not None
                else None
            ),
            rejection_reason=body.rejection_reason,
            closed_at=body.closed_at,
            notes=body.notes,
        ),
    )
    return _claim_to_response(dto)


# ----- Claim payouts (nested under claim) -----


@router.get(
    "/{claim_id}/payouts",
    response_model=list[InsuranceClaimPayoutResponse],
)
async def list_insurance_claim_payouts(
    claim_id: str,
    use_case: Annotated[
        ListInsuranceClaimPayoutsUseCase,
        Depends(get_list_insurance_claim_payouts_use_case),
    ],
):
    dtos = await use_case.execute(claim_id)
    return [_payout_to_response(d) for d in dtos]


@router.post(
    "/{claim_id}/payouts",
    response_model=InsuranceClaimPayoutResponse,
    status_code=201,
)
async def create_insurance_claim_payout(
    claim_id: str,
    body: InsuranceClaimPayoutCreate,
    use_case: Annotated[
        CreateInsuranceClaimPayoutUseCase,
        Depends(get_create_insurance_claim_payout_use_case),
    ],
):
    dto = await use_case.execute(
        InsuranceClaimPayoutCreateDTO(
            insurance_claim_id=claim_id,
            payout_date=body.payout_date,
            amount=Decimal(str(body.amount)),
            currency=body.currency,
            reference=body.reference,
            payment_method=body.payment_method,
        )
    )
    return _payout_to_response(dto)
