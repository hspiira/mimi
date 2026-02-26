"""Composition root: all FastAPI Depends for DB, repos, and use cases.

Routes must use only Depends(get_*) from this module. No manual
instantiation of repositories or services in endpoint modules.
"""

from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.use_cases.lpo import IssueLpoUseCase, ListLposUseCase
from app.application.use_cases.purchase_request import (
    CreatePurchaseRequestUseCase,
    ListPurchaseRequestsUseCase,
    UpdatePurchaseRequestStatusUseCase,
)
from app.application.use_cases.quotation import (
    CreateQuotationUseCase,
    ListQuotationsByPurchaseRequestUseCase,
    UpdateQuotationStatusUseCase,
)
from app.application.use_cases.supplier import CreateSupplierUseCase, ListSuppliersUseCase
from app.core.config import Settings, get_settings
from app.infrastructure.persistence.database import get_db, get_db_transactional
from app.infrastructure.persistence.repositories.lpo_repo import LpoRepository
from app.infrastructure.persistence.repositories.purchase_request_repo import (
    PurchaseRequestRepository,
)
from app.infrastructure.persistence.repositories.quotation_repo import QuotationRepository
from app.infrastructure.persistence.repositories.supplier_repo import SupplierRepository
from app.infrastructure.persistence.services.lpo_number_generator import (
    LpoNumberGenerator,
)

__all__ = [
    "get_settings_dep",
    "get_db",
    "get_db_transactional",
    "get_supplier_repository",
    "get_supplier_repository_transactional",
    "get_create_supplier_use_case",
    "get_list_suppliers_use_case",
    "get_purchase_request_repository",
    "get_purchase_request_repository_transactional",
    "get_create_purchase_request_use_case",
    "get_list_purchase_requests_use_case",
    "get_update_purchase_request_status_use_case",
    "get_quotation_repository",
    "get_quotation_repository_transactional",
    "get_create_quotation_use_case",
    "get_list_quotations_by_purchase_request_use_case",
    "get_update_quotation_status_use_case",
    "get_lpo_repository",
    "get_lpo_repository_transactional",
    "get_lpo_number_generator",
    "get_issue_lpo_use_case",
    "get_list_lpos_use_case",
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


async def get_purchase_request_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> PurchaseRequestRepository:
    """Purchase request repository for read operations."""
    return PurchaseRequestRepository(session)


async def get_purchase_request_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> PurchaseRequestRepository:
    """Purchase request repository for write operations (same transaction)."""
    return PurchaseRequestRepository(session)


def get_create_purchase_request_use_case(
    repo: Annotated[
        PurchaseRequestRepository,
        Depends(get_purchase_request_repository_transactional),
    ],
) -> CreatePurchaseRequestUseCase:
    """Create purchase request use case (transactional)."""
    return CreatePurchaseRequestUseCase(repo)


def get_list_purchase_requests_use_case(
    repo: Annotated[
        PurchaseRequestRepository, Depends(get_purchase_request_repository)
    ],
) -> ListPurchaseRequestsUseCase:
    """List purchase requests use case."""
    return ListPurchaseRequestsUseCase(repo)


async def get_quotation_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> QuotationRepository:
    """Quotation repository for read operations."""
    return QuotationRepository(session)


async def get_quotation_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> QuotationRepository:
    """Quotation repository for write operations (same transaction)."""
    return QuotationRepository(session)


def get_create_quotation_use_case(
    repo: Annotated[
        QuotationRepository,
        Depends(get_quotation_repository_transactional),
    ],
) -> CreateQuotationUseCase:
    """Create quotation use case (transactional)."""
    return CreateQuotationUseCase(repo)


def get_list_quotations_by_purchase_request_use_case(
    repo: Annotated[QuotationRepository, Depends(get_quotation_repository)],
) -> ListQuotationsByPurchaseRequestUseCase:
    """List quotations by purchase request use case."""
    return ListQuotationsByPurchaseRequestUseCase(repo)


def get_update_quotation_status_use_case(
    repo: Annotated[
        QuotationRepository,
        Depends(get_quotation_repository_transactional),
    ],
) -> UpdateQuotationStatusUseCase:
    """Update quotation status use case (transactional)."""
    return UpdateQuotationStatusUseCase(repo)


def get_update_purchase_request_status_use_case(
    repo: Annotated[
        PurchaseRequestRepository,
        Depends(get_purchase_request_repository_transactional),
    ],
    quotation_repo: Annotated[
        QuotationRepository,
        Depends(get_quotation_repository_transactional),
    ],
) -> UpdatePurchaseRequestStatusUseCase:
    """Update purchase request status use case (transactional)."""
    return UpdatePurchaseRequestStatusUseCase(repo, quotation_repo)


async def get_lpo_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> LpoRepository:
    """LPO repository for read operations."""
    return LpoRepository(session)


async def get_lpo_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> LpoRepository:
    """LPO repository for write operations (same transaction)."""
    return LpoRepository(session)


def get_lpo_number_generator(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> LpoNumberGenerator:
    """LPO number generator (uses same transactional session as issue LPO)."""
    return LpoNumberGenerator(session)


def get_issue_lpo_use_case(
    lpo_repo: Annotated[
        LpoRepository,
        Depends(get_lpo_repository_transactional),
    ],
    quotation_repo: Annotated[
        QuotationRepository,
        Depends(get_quotation_repository_transactional),
    ],
    purchase_request_repo: Annotated[
        PurchaseRequestRepository,
        Depends(get_purchase_request_repository_transactional),
    ],
    lpo_number_generator: Annotated[
        LpoNumberGenerator,
        Depends(get_lpo_number_generator),
    ],
) -> IssueLpoUseCase:
    """Issue LPO use case (transactional)."""
    return IssueLpoUseCase(
        lpo_repo=lpo_repo,
        quotation_repo=quotation_repo,
        purchase_request_repo=purchase_request_repo,
        lpo_number_generator=lpo_number_generator,
    )


def get_list_lpos_use_case(
    repo: Annotated[LpoRepository, Depends(get_lpo_repository)],
) -> ListLposUseCase:
    """List LPOs use case."""
    return ListLposUseCase(repo)
