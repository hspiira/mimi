"""Supplier domain entity. Identity and core attributes; no infrastructure."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Supplier:
    """Supplier in the procurement pipeline.

    Identity: id. Used when creating quotations and LPOs.
    """

    id: str
    name: str

    def __post_init__(self) -> None:
        if not (self.name and self.name.strip()):
            raise ValueError("Supplier name must be non-empty")
