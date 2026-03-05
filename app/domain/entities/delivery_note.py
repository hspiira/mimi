"""Delivery note domain entity. Records delivery against an LPO."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import DeliveryNoteStatus
from app.domain.entities.lpo import Lpo
from app.domain.exceptions import ValidationException
from app.domain.value_objects import Money


@dataclass(frozen=True, slots=True)
class DeliveryNote:
    """Delivery note: quantity/value delivered against an LPO.

    Invariant: delivered amount cannot exceed LPO amount (partial deliveries allowed).
    Validate via Lpo.validate_delivery_total when creating a new delivery note.
    """

    id: str
    lpo_id: str
    amount: Money
    status: DeliveryNoteStatus
    delivered_at: datetime | None

    def validate_against_lpo(self, lpo: Lpo) -> None:
        """Raise ValidationException if this delivery's amount exceeds the LPO amount.

        For a single new delivery, use lpo.validate_delivery_total(Money(0), self.amount).
        This method is for convenience when you have the LPO and this note only.
        """
        if self.amount.currency != lpo.amount.currency:
            raise ValidationException(
                f"Delivery currency {self.amount.currency} does not match LPO currency {lpo.amount.currency}",
                field="amount",
            )
        if self.amount > lpo.amount:
            raise ValidationException(
                f"Delivery amount {self.amount} exceeds LPO amount {lpo.amount}",
                field="amount",
            )
