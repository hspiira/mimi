"""Composition root: all FastAPI Depends for DB, repos, and use cases.

Routes must use only Depends(get_*) from this module. No manual
instantiation of repositories or services in endpoint modules.
"""

from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.use_cases.supplier import CreateSupplierUseCase, ListSuppliersUseCase
from app.core.config import Settings, get_settings
from app.infrastructure.persistence.database import get_db, get_db_transactional
from app.infrastructure.persistence.repositories.supplier_repo import SupplierRepository

__all__ = [
    "get_settings_dep",
    "get_db",
    "get_db_transactional",
    "get_supplier_repository",
    "get_supplier_repository_transactional",
    "get_create_supplier_use_case",
    "get_list_suppliers_use_case",
]


def get_settings_dep() -> Settings:
    """Dependency that returns application settings."""
    return get_settings()


async def get_supplier_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> SupplierRepository:
    """Supplier repository for read operations."""
    return SupplierRepository(session)


async def get_supplier_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> SupplierRepository:
    """Supplier repository for write operations (same transaction)."""
    return SupplierRepository(session)


def get_create_supplier_use_case(
    repo: Annotated[SupplierRepository, Depends(get_supplier_repository_transactional)],
) -> CreateSupplierUseCase:
    """Create supplier use case (transactional)."""
    return CreateSupplierUseCase(repo)


def get_list_suppliers_use_case(
    repo: Annotated[SupplierRepository, Depends(get_supplier_repository)],
) -> ListSuppliersUseCase:
    """List suppliers use case."""
    return ListSuppliersUseCase(repo)
