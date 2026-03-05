"""DTOs for insurance policy and claim use cases."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


# ----- InsurancePolicy -----


@dataclass(frozen=True)
class InsurancePolicyResult:
    id: str
    policy_number: str
    insurer_vendor_id: str
    policy_type: str
    start_date: date
    end_date: date
    total_sum_insured_amount: Decimal | None
    total_sum_insured_currency: str | None
    premium_amount: Decimal | None
    premium_currency: str | None
    deductible_amount: Decimal | None
    status: str
    notes: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class InsurancePolicyCreate:
    policy_number: str
    insurer_vendor_id: str
    policy_type: str
    start_date: date
    end_date: date
    total_sum_insured_amount: Decimal | None = None
    total_sum_insured_currency: str | None = None
    premium_amount: Decimal | None = None
    premium_currency: str | None = None
    deductible_amount: Decimal | None = None
    status: str = "ACTIVE"
    notes: str | None = None
    created_by: str | None = None
    updated_by: str | None = None


@dataclass(frozen=True)
class InsurancePolicyUpdate:
    status: str | None = None
    total_sum_insured_amount: Decimal | None = None
    total_sum_insured_currency: str | None = None
    premium_amount: Decimal | None = None
    premium_currency: str | None = None
    deductible_amount: Decimal | None = None
    notes: str | None = None
    updated_by: str | None = None


# ----- InsurancePolicyAsset -----


@dataclass(frozen=True)
class InsurancePolicyAssetResult:
    id: str
    insurance_policy_id: str
    asset_id: str | None
    asset_category_id: str | None
    sum_insured_amount: Decimal | None
    sum_insured_currency: str | None
    created_at: datetime


@dataclass(frozen=True)
class InsurancePolicyAssetCreate:
    insurance_policy_id: str
    asset_id: str | None = None
    asset_category_id: str | None = None
    sum_insured_amount: Decimal | None = None
    sum_insured_currency: str | None = None


# ----- InsuranceEndorsement -----


@dataclass(frozen=True)
class InsuranceEndorsementResult:
    id: str
    insurance_policy_id: str
    endorsement_number: str
    effective_date: date
    description: str | None
    change_type: str | None
    created_at: datetime
    created_by: str | None


@dataclass(frozen=True)
class InsuranceEndorsementCreate:
    insurance_policy_id: str
    endorsement_number: str
    effective_date: date
    description: str | None = None
    change_type: str | None = None
    created_by: str | None = None


# ----- InsuranceClaim -----


@dataclass(frozen=True)
class InsuranceClaimResult:
    id: str
    claim_number: str
    insurance_policy_id: str
    asset_id: str | None
    claim_type: str
    incident_date: date | None
    incident_description: str | None
    reported_to_insurer_at: datetime | None
    status: str
    claimed_amount: Decimal | None
    claimed_currency: str | None
    approved_amount: Decimal | None
    paid_amount: Decimal | None
    rejection_reason: str | None
    closed_at: datetime | None
    notes: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class InsuranceClaimCreate:
    claim_number: str
    insurance_policy_id: str
    claim_type: str
    asset_id: str | None = None
    incident_date: date | None = None
    incident_description: str | None = None
    reported_to_insurer_at: datetime | None = None
    status: str = "DRAFT"
    claimed_amount: Decimal | None = None
    claimed_currency: str | None = None
    notes: str | None = None
    created_by: str | None = None
    updated_by: str | None = None


@dataclass(frozen=True)
class InsuranceClaimUpdate:
    status: str | None = None
    approved_amount: Decimal | None = None
    paid_amount: Decimal | None = None
    rejection_reason: str | None = None
    closed_at: datetime | None = None
    notes: str | None = None
    updated_by: str | None = None


# ----- InsuranceClaimPayout -----


@dataclass(frozen=True)
class InsuranceClaimPayoutResult:
    id: str
    insurance_claim_id: str
    payout_date: date
    amount: Decimal
    currency: str
    reference: str | None
    payment_method: str | None
    reconciled_at: datetime | None
    created_at: datetime
    created_by: str | None


@dataclass(frozen=True)
class InsuranceClaimPayoutCreate:
    insurance_claim_id: str
    payout_date: date
    amount: Decimal
    currency: str
    reference: str | None = None
    payment_method: str | None = None
    created_by: str | None = None
