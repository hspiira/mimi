"""Supplier domain concept (optional; DTOs used at application boundary)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Supplier:
    """Minimal supplier identity for domain use. No infra imports."""

    id: str
    name: str
