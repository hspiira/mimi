"""ORM models. Import all so Alembic can see metadata."""

from app.infrastructure.persistence.models.supplier import Supplier

__all__ = ["Supplier"]
