"""Money value object. Currency + minor units; no float arithmetic."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """Immutable amount in a currency. amount_minor is in smallest unit (e.g. cents)."""

    currency: str
    amount_minor: int

    def __post_init__(self) -> None:
        if self.amount_minor < 0:
            raise ValueError("amount_minor must be non-negative")
