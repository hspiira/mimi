"""LPO number value object. Single source of truth for format and validation."""

from __future__ import annotations

import re
from dataclasses import dataclass

# Format: LPO-YYYY-NNNNN (e.g. LPO-2026-00001). Sequence is 1..99999 per year.
_LPO_PATTERN = re.compile(r"^LPO-(\d{4})-(\d{5})$")
_YEAR_MIN = 2000
_YEAR_MAX = 2100
_SEQUENCE_MIN = 1
_SEQUENCE_MAX = 99_999


@dataclass(frozen=True, slots=True)
class LpoNumber:
    """Immutable LPO business identifier.

    Format: LPO-YYYY-NNNNN (e.g. LPO-2026-00001).
    Use parse() to validate a string; use format() to build from year + sequence
    (e.g. from the sequence generator in infrastructure).
    """

    value: str

    def __post_init__(self) -> None:
        if not self.value or not _LPO_PATTERN.match(self.value):
            raise ValueError(
                f"Invalid LPO number: expected LPO-YYYY-NNNNN (e.g. LPO-2026-00001), got {self.value!r}"
            )
        year, seq_str = _LPO_PATTERN.match(self.value).groups()
        y, s = int(year), int(seq_str)
        if not (_YEAR_MIN <= y <= _YEAR_MAX):
            raise ValueError(f"LPO year must be {_YEAR_MIN}..{_YEAR_MAX}, got {y}")
        if not (_SEQUENCE_MIN <= s <= _SEQUENCE_MAX):
            raise ValueError(
                f"LPO sequence must be {_SEQUENCE_MIN}..{_SEQUENCE_MAX}, got {s}"
            )

    # -------------------------------------------------------------------------
    # Constructors
    # -------------------------------------------------------------------------

    @classmethod
    def parse(cls, raw: str) -> LpoNumber:
        """Parse and validate a string into an LpoNumber. Raises ValueError if invalid."""
        return cls(value=raw.strip())

    @classmethod
    def format(cls, year: int, sequence: int) -> LpoNumber:
        """Build an LpoNumber from year and sequence. Single source of truth for format."""
        if not (_YEAR_MIN <= year <= _YEAR_MAX):
            raise ValueError(f"year must be {_YEAR_MIN}..{_YEAR_MAX}, got {year}")
        if not (_SEQUENCE_MIN <= sequence <= _SEQUENCE_MAX):
            raise ValueError(
                f"sequence must be {_SEQUENCE_MIN}..{_SEQUENCE_MAX}, got {sequence}"
            )
        value = f"LPO-{year}-{sequence:05d}"
        return cls(value=value)

    # -------------------------------------------------------------------------
    # Properties
    # -------------------------------------------------------------------------

    @property
    def year(self) -> int:
        """Calendar year embedded in the LPO number."""
        m = _LPO_PATTERN.match(self.value)
        return int(m.group(1))

    @property
    def sequence(self) -> int:
        """Sequence number within the year (1-based)."""
        m = _LPO_PATTERN.match(self.value)
        return int(m.group(2))

    # -------------------------------------------------------------------------
    # String / repr
    # -------------------------------------------------------------------------

    def __str__(self) -> str:
        return self.value

    def __repr__(self) -> str:
        return f"LpoNumber(value={self.value!r})"
