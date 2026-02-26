"""LPO number generator interface. Single source of truth for format and sequence."""

from typing import Protocol


class ILpoNumberGenerator(Protocol):
    """Protocol for generating unique LPO numbers. Implemented in infrastructure."""

    async def generate(self) -> str:
        """Generate next LPO number (unique, immutable once issued)."""
        ...
