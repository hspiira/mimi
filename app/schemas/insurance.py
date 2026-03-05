"""Request/response schemas for insurance API."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


# ----- InsurancePolicy -----


class InsurancePolicyCreate(BaseModel):
    policy_number: str = Field(..., max_length=64)
    insurer_vendor_id: str
    policy_type: str = Field(..., max_length=32)
    start_date: date
    end_date: date
    total_sum_insured_amount: float | None = None
    total_sum_insured_currency: str | None = Field(None, max_length=3)
    premium_amount: float | None = None
    premium_currency: str | None = Field(None, max_length=3)
    deductible_amount: float | None = None
    status: str = Field("ACTIVE", max_length=32)
    notes: str | None = None


class InsurancePolicyUpdate(BaseModel):
    status: str | None = Field(None, max_length=32)
    total_sum_insured_amount: float | None = None
    total_sum_insured_currency: str | None = Field(None, max_length=3)
    premium_amount: float | None = None
    premium_currency: str | None = Field(None, max_length=3)
    deductible_amount: float | None = None
    notes: str | None = None


class InsurancePolicyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    policy_number: str
    insurer_vendor_id: str
    policy_type: str
    start_date: date
    end_date: date
    total_sum_insured_amount: float | None
    total_sum_insured_currency: str | None
    premium_amount: float | None
    premium_currency: str | None
    deductible_amount: float | None
    status: str
    notes: str | None
    created_at: datetime
    updated_at: datetime


# ----- InsurancePolicyAsset -----


class InsurancePolicyAssetCreate(BaseModel):
    asset_id: str | None = None
    asset_category_id: str | None = None
    sum_insured_amount: float | None = None
    sum_insured_currency: str | None = Field(None, max_length=3)


class InsurancePolicyAssetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    insurance_policy_id: str
    asset_id: str | None
    asset_category_id: str | None
    sum_insured_amount: float | None
    sum_insured_currency: str | None
    created_at: datetime


# ----- InsuranceEndorsement -----


class InsuranceEndorsementCreate(BaseModel):
    endorsement_number: str = Field(..., max_length=64)
    effective_date: date
    description: str | None = None
    change_type: str | None = Field(None, max_length=32)


class InsuranceEndorsementResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    insurance_policy_id: str
    endorsement_number: str
    effective_date: date
    description: str | None
    change_type: str | None
    created_at: datetime
    created_by: str | None


# ----- InsuranceClaim -----


class InsuranceClaimCreate(BaseModel):
    claim_number: str = Field(..., max_length=64)
    insurance_policy_id: str
    claim_type: str = Field(..., max_length=32)
    asset_id: str | None = None
    incident_date: date | None = None
    incident_description: str | None = None
    reported_to_insurer_at: datetime | None = None
    status: str = Field("DRAFT", max_length=32)
    claimed_amount: float | None = None
    claimed_currency: str | None = Field(None, max_length=3)
    notes: str | None = None


class InsuranceClaimUpdate(BaseModel):
    status: str | None = Field(None, max_length=32)
    approved_amount: float | None = None
    paid_amount: float | None = None
    rejection_reason: str | None = None
    closed_at: datetime | None = None
    notes: str | None = None


class InsuranceClaimResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    claim_number: str
    insurance_policy_id: str
    asset_id: str | None
    claim_type: str
    incident_date: date | None
    incident_description: str | None
    reported_to_insurer_at: datetime | None
    status: str
    claimed_amount: float | None
    claimed_currency: str | None
    approved_amount: float | None
    paid_amount: float | None
    rejection_reason: str | None
    closed_at: datetime | None
    notes: str | None
    created_at: datetime
    updated_at: datetime


# ----- InsuranceClaimPayout -----


class InsuranceClaimPayoutCreate(BaseModel):
    payout_date: date
    amount: float = Field(..., gt=0)
    currency: str = Field(..., max_length=3)
    reference: str | None = Field(None, max_length=128)
    payment_method: str | None = Field(None, max_length=32)


class InsuranceClaimPayoutResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    insurance_claim_id: str
    payout_date: date
    amount: float
    currency: str
    reference: str | None
    payment_method: str | None
    reconciled_at: datetime | None
    created_at: datetime
    created_by: str | None
