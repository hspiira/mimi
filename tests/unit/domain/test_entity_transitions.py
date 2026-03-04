"""Domain entity transition and validation tests."""

from datetime import datetime

import pytest

from app.domain.entities.budget import Budget
from app.domain.entities.lpo import Lpo
from app.domain.entities.purchase_request import PurchaseRequest
from app.domain.entities.quotation import Quotation
from app.domain.enums import (
    BudgetStatus,
    LpoStatus,
    PurchaseRequestStatus,
    QuotationStatus,
)
from app.domain.exceptions import TransitionViolationException, ValidationException
from app.domain.value_objects import LpoNumber, Money


# --- PurchaseRequest ---


def test_purchase_request_submit_emits_event() -> None:
    pr = PurchaseRequest(
        id="pr1",
        status=PurchaseRequestStatus.DRAFT,
        requester_ref="u1",
        description="Test",
    )
    occurred = datetime.now()
    new_pr, event = pr.submit(occurred)
    assert new_pr.status == PurchaseRequestStatus.SUBMITTED
    assert event.entity_type == "purchase_request"
    assert event.entity_id == "pr1"
    assert event.payload.get("action") == "submitted"
    assert event.occurred_at == occurred


def test_purchase_request_submit_invalid_transition_raises() -> None:
    pr = PurchaseRequest(
        id="pr1",
        status=PurchaseRequestStatus.CLOSED,
        requester_ref="u1",
        description="Test",
    )
    with pytest.raises(TransitionViolationException):
        pr.submit(datetime.now())


def test_purchase_request_transition_to_generic() -> None:
    pr = PurchaseRequest(
        id="pr1",
        status=PurchaseRequestStatus.DRAFT,
        requester_ref="u1",
        description="Test",
    )
    new = pr.transition_to(PurchaseRequestStatus.SUBMITTED)
    assert new.status == PurchaseRequestStatus.SUBMITTED


# --- Quotation ---


def test_quotation_accept_emits_event() -> None:
    m = Money(currency="USD", amount_minor=1000)
    q = Quotation(
        id="q1",
        purchase_request_id="pr1",
        supplier_id="s1",
        amount=m,
        status=QuotationStatus.PENDING,
    )
    occurred = datetime.now()
    new_q, event = q.accept(occurred)
    assert new_q.status == QuotationStatus.ACCEPTED
    assert event.entity_type == "quotation"
    assert event.payload.get("action") == "accepted"


def test_quotation_reject_no_event() -> None:
    m = Money(currency="USD", amount_minor=1000)
    q = Quotation(
        id="q1",
        purchase_request_id="pr1",
        supplier_id="s1",
        amount=m,
        status=QuotationStatus.PENDING,
    )
    new_q = q.reject()
    assert new_q.status == QuotationStatus.REJECTED


# --- Lpo validate_delivery_total ---


def test_lpo_validate_delivery_total_ok() -> None:
    ln = LpoNumber.parse("LPO-2026-00001")
    amount = Money(currency="USD", amount_minor=1000)
    lpo = Lpo(
        id="l1",
        lpo_number=ln,
        quotation_id="q1",
        purchase_request_id="pr1",
        supplier_id="s1",
        amount=amount,
        status=LpoStatus.ISSUED,
        issued_at=None,
    )
    current = Money(currency="USD", amount_minor=400)
    additional = Money(currency="USD", amount_minor=300)
    lpo.validate_delivery_total(current, additional)  # 700 <= 1000, no raise


def test_lpo_validate_delivery_total_exceeds_raises() -> None:
    ln = LpoNumber.parse("LPO-2026-00001")
    amount = Money(currency="USD", amount_minor=1000)
    lpo = Lpo(
        id="l1",
        lpo_number=ln,
        quotation_id="q1",
        purchase_request_id="pr1",
        supplier_id="s1",
        amount=amount,
        status=LpoStatus.ISSUED,
        issued_at=None,
    )
    current = Money(currency="USD", amount_minor=600)
    additional = Money(currency="USD", amount_minor=500)
    with pytest.raises(ValidationException) as exc_info:
        lpo.validate_delivery_total(current, additional)
    assert "exceed" in str(exc_info.value).lower()


# --- Budget validate_reservation ---


def test_budget_validate_reservation_ok() -> None:
    amount = Money(currency="USD", amount_minor=5000)
    budget = Budget(
        id="b1",
        name="Pool",
        amount=amount,
        status=BudgetStatus.ACTIVE,
    )
    current = Money(currency="USD", amount_minor=2000)
    additional = Money(currency="USD", amount_minor=1500)
    budget.validate_reservation(current, additional)  # 3500 <= 5000


def test_budget_validate_reservation_exceeds_raises() -> None:
    amount = Money(currency="USD", amount_minor=5000)
    budget = Budget(
        id="b1",
        name="Pool",
        amount=amount,
        status=BudgetStatus.ACTIVE,
    )
    current = Money(currency="USD", amount_minor=4000)
    additional = Money(currency="USD", amount_minor=2000)
    with pytest.raises(ValidationException) as exc_info:
        budget.validate_reservation(current, additional)
    assert "exceed" in str(exc_info.value).lower()
