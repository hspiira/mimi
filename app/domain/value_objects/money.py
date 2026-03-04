"""Money value object. Currency + minor units; no float arithmetic."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Iterable


@dataclass(frozen=True, slots=True)
class Money:
    """Immutable amount in a currency.

    - ``currency``: ISO 4217 code (e.g. ``USD``, ``UGX``).
    - ``amount_minor``: integer in smallest unit (e.g. cents).
    """

    currency: str
    amount_minor: int

    def __post_init__(self) -> None:
        if not self.currency or len(self.currency) < 3:
            raise ValueError("currency must be a non-empty ISO code like 'USD'")

    # Constructors

    @classmethod
    def from_major(
        cls,
        currency: str,
        amount: Decimal,
        minor_units: int = 2,
    ) -> Money:
        """Create Money from major units (e.g. 10.50) using Decimal."""
        q = Decimal(10) ** -minor_units
        quantized = amount.quantize(q, rounding=ROUND_HALF_UP)
        amount_minor = int(quantized * (10**minor_units))
        return cls(currency=currency.upper(), amount_minor=amount_minor)

    @classmethod
    def from_minor(cls, currency: str, amount_minor: int) -> Money:
        """Create Money directly from minor units."""
        return cls(currency=currency.upper(), amount_minor=amount_minor)

    # Basic properties

    @property
    def major(self) -> Decimal:
        """Amount in major units as Decimal (e.g. 10.50)."""
        return Decimal(self.amount_minor) / Decimal(100)

    # Internal helpers

    def _check_same_currency(self, other: Money) -> None:
        if self.currency != other.currency:
            raise ValueError(f"Currency mismatch: {self.currency} vs {other.currency}")

    # Arithmetic

    def __add__(self, other: Money) -> Money:
        self._check_same_currency(other)
        return type(self)(
            currency=self.currency,
            amount_minor=self.amount_minor + other.amount_minor,
        )

    def __sub__(self, other: Money) -> Money:
        self._check_same_currency(other)
        return type(self)(
            currency=self.currency,
            amount_minor=self.amount_minor - other.amount_minor,
        )

    def __mul__(self, factor: int | Decimal) -> Money:
        if isinstance(factor, int):
            return type(self)(
                currency=self.currency,
                amount_minor=self.amount_minor * factor,
            )
        if isinstance(factor, Decimal):
            return type(self).from_major(self.currency, self.major * factor)
        raise TypeError("Money can only be multiplied by int or Decimal")

    __rmul__ = __mul__

    def __truediv__(self, divisor: int | Decimal) -> Money:
        if isinstance(divisor, int):
            if divisor == 0:
                raise ZeroDivisionError
            return type(self).from_major(
                self.currency,
                self.major / Decimal(divisor),
            )
        if isinstance(divisor, Decimal):
            if divisor == 0:
                raise ZeroDivisionError
            return type(self).from_major(self.currency, self.major / divisor)
        raise TypeError("Money can only be divided by int or Decimal")

    # Comparisons

    def __lt__(self, other: Money) -> bool:
        self._check_same_currency(other)
        return self.amount_minor < other.amount_minor

    def __le__(self, other: Money) -> bool:
        self._check_same_currency(other)
        return self.amount_minor <= other.amount_minor

    def __gt__(self, other: Money) -> bool:
        self._check_same_currency(other)
        return self.amount_minor > other.amount_minor

    def __ge__(self, other: Money) -> bool:
        self._check_same_currency(other)
        return self.amount_minor >= other.amount_minor

    # Allocation / splitting

    def allocate(self, ratios: Iterable[int]) -> list[Money]:
        """Split amount across integer ratios, distributing remainder fairly."""
        ratios_list = list(ratios)
        if not ratios_list or any(r < 0 for r in ratios_list):
            raise ValueError("ratios must be non-empty and non-negative")
        total = sum(ratios_list)
        if total <= 0:
            raise ValueError("sum of ratios must be > 0")

        base_shares = [(self.amount_minor * r) // total for r in ratios_list]
        remainder = self.amount_minor - sum(base_shares)

        shares = base_shares[:]
        for i in range(remainder):
            shares[i] += 1

        return [
            type(self)(currency=self.currency, amount_minor=amt) for amt in shares
        ]

    # String / repr

    def __str__(self) -> str:
        return f"{self.currency} {self.major:.2f}"

    def __repr__(self) -> str:
        return f"Money(currency={self.currency!r}, amount_minor={self.amount_minor})"
