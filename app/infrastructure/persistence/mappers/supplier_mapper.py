"""Supplier ORM ↔ domain entity mapping."""

from app.domain.entities.supplier import Supplier as SupplierEntity
from app.infrastructure.persistence.models.supplier import (
    Supplier as SupplierModel,
)


def supplier_to_entity(model: SupplierModel) -> SupplierEntity:
    """Map ORM model to domain entity."""
    return SupplierEntity(id=model.id, name=model.name)
