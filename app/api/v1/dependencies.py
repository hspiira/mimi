"""Composition root: all FastAPI Depends for DB, repos, and use cases.

Routes must use only Depends(get_*) from this module. No manual
instantiation of repositories or services in endpoint modules.
"""

from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.use_cases.audit_log import (
    ListAuditLogUseCase,
    RecordAuditEventUseCase,
)
from app.application.use_cases.budget import (
    CreateBudgetReservationUseCase,
    CreateBudgetUseCase,
    ListBudgetReservationsByBudgetUseCase,
    ListBudgetsUseCase,
)
from app.application.use_cases.claim import CreateClaimUseCase, ListClaimsByLpoUseCase
from app.application.use_cases.delivery_note import (
    CreateDeliveryNoteUseCase,
    ListDeliveryNotesByLpoUseCase,
)
from app.application.use_cases.invoice import (
    CreateInvoiceUseCase,
    ListInvoicesByLpoUseCase,
)
from app.application.use_cases.lpo import IssueLpoUseCase, ListLposUseCase
from app.application.use_cases.payment import (
    CreatePaymentUseCase,
    ListPaymentsByInvoiceUseCase,
)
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
from app.infrastructure.persistence.repositories.audit_log_repo import AuditLogRepository
from app.infrastructure.persistence.repositories.budget_repo import (
    BudgetRepository,
    BudgetReservationRepository,
)
from app.infrastructure.persistence.repositories.claim_repo import ClaimRepository
from app.infrastructure.persistence.repositories.domain_event_repo import (
    DomainEventRepository,
)
from app.infrastructure.persistence.repositories.delivery_note_repo import (
    DeliveryNoteRepository,
)
from app.infrastructure.persistence.repositories.invoice_repo import InvoiceRepository
from app.infrastructure.persistence.repositories.lpo_repo import LpoRepository
from app.infrastructure.persistence.repositories.payment_repo import PaymentRepository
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
    "get_domain_event_repository_transactional",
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
    "get_delivery_note_repository",
    "get_delivery_note_repository_transactional",
    "get_create_delivery_note_use_case",
    "get_list_delivery_notes_by_lpo_use_case",
    "get_invoice_repository",
    "get_invoice_repository_transactional",
    "get_create_invoice_use_case",
    "get_list_invoices_by_lpo_use_case",
    "get_payment_repository",
    "get_payment_repository_transactional",
    "get_create_payment_use_case",
    "get_list_payments_by_invoice_use_case",
    "get_budget_repository",
    "get_budget_repository_transactional",
    "get_budget_reservation_repository",
    "get_budget_reservation_repository_transactional",
    "get_create_budget_use_case",
    "get_list_budgets_use_case",
    "get_create_budget_reservation_use_case",
    "get_list_budget_reservations_by_budget_use_case",
    "get_claim_repository",
    "get_claim_repository_transactional",
    "get_create_claim_use_case",
    "get_list_claims_by_lpo_use_case",
    "get_audit_log_repository",
    "get_audit_log_repository_transactional",
    "get_record_audit_event_use_case",
    "get_list_audit_log_use_case",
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
    event_repo: Annotated[
        DomainEventRepository,
        Depends(get_domain_event_repository_transactional),
    ],
) -> UpdateQuotationStatusUseCase:
    """Update quotation status use case (transactional)."""
    return UpdateQuotationStatusUseCase(repo, event_repo)


async def get_domain_event_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> DomainEventRepository:
    """Domain event repository (same transaction as aggregate updates)."""
    return DomainEventRepository(session)


def get_update_purchase_request_status_use_case(
    repo: Annotated[
        PurchaseRequestRepository,
        Depends(get_purchase_request_repository_transactional),
    ],
    quotation_repo: Annotated[
        QuotationRepository,
        Depends(get_quotation_repository_transactional),
    ],
    event_repo: Annotated[
        DomainEventRepository,
        Depends(get_domain_event_repository_transactional),
    ],
) -> UpdatePurchaseRequestStatusUseCase:
    """Update purchase request status use case (transactional)."""
    return UpdatePurchaseRequestStatusUseCase(repo, quotation_repo, event_repo)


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


async def get_delivery_note_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> DeliveryNoteRepository:
    """Delivery note repository for read operations."""
    return DeliveryNoteRepository(session)


async def get_delivery_note_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> DeliveryNoteRepository:
    """Delivery note repository for write operations (same transaction)."""
    return DeliveryNoteRepository(session)


def get_create_delivery_note_use_case(
    delivery_repo: Annotated[
        DeliveryNoteRepository,
        Depends(get_delivery_note_repository_transactional),
    ],
    lpo_repo: Annotated[LpoRepository, Depends(get_lpo_repository)],
) -> CreateDeliveryNoteUseCase:
    """Create delivery note use case (transactional)."""
    return CreateDeliveryNoteUseCase(delivery_repo, lpo_repo)


def get_list_delivery_notes_by_lpo_use_case(
    repo: Annotated[
        DeliveryNoteRepository, Depends(get_delivery_note_repository)
    ],
) -> ListDeliveryNotesByLpoUseCase:
    """List delivery notes by LPO use case."""
    return ListDeliveryNotesByLpoUseCase(repo)


async def get_invoice_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> InvoiceRepository:
    """Invoice repository for read operations."""
    return InvoiceRepository(session)


async def get_invoice_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> InvoiceRepository:
    """Invoice repository for write operations (same transaction)."""
    return InvoiceRepository(session)


def get_create_invoice_use_case(
    invoice_repo: Annotated[
        InvoiceRepository,
        Depends(get_invoice_repository_transactional),
    ],
    delivery_repo: Annotated[
        DeliveryNoteRepository,
        Depends(get_delivery_note_repository),
    ],
    lpo_repo: Annotated[LpoRepository, Depends(get_lpo_repository)],
) -> CreateInvoiceUseCase:
    """Create invoice use case (transactional)."""
    return CreateInvoiceUseCase(invoice_repo, delivery_repo, lpo_repo)


def get_list_invoices_by_lpo_use_case(
    repo: Annotated[InvoiceRepository, Depends(get_invoice_repository)],
) -> ListInvoicesByLpoUseCase:
    """List invoices by LPO use case."""
    return ListInvoicesByLpoUseCase(repo)


async def get_payment_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> PaymentRepository:
    """Payment repository for read operations."""
    return PaymentRepository(session)


async def get_payment_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> PaymentRepository:
    """Payment repository for write operations (same transaction)."""
    return PaymentRepository(session)


def get_create_payment_use_case(
    payment_repo: Annotated[
        PaymentRepository,
        Depends(get_payment_repository_transactional),
    ],
    invoice_repo: Annotated[
        InvoiceRepository,
        Depends(get_invoice_repository),
    ],
) -> CreatePaymentUseCase:
    """Create payment use case (transactional)."""
    return CreatePaymentUseCase(payment_repo, invoice_repo)


def get_list_payments_by_invoice_use_case(
    repo: Annotated[PaymentRepository, Depends(get_payment_repository)],
) -> ListPaymentsByInvoiceUseCase:
    """List payments by invoice use case."""
    return ListPaymentsByInvoiceUseCase(repo)


async def get_budget_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> BudgetRepository:
    """Budget repository for read operations."""
    return BudgetRepository(session)


async def get_budget_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> BudgetRepository:
    """Budget repository for write operations (same transaction)."""
    return BudgetRepository(session)


async def get_budget_reservation_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> BudgetReservationRepository:
    """Budget reservation repository for read operations."""
    return BudgetReservationRepository(session)


async def get_budget_reservation_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> BudgetReservationRepository:
    """Budget reservation repository for write operations (same transaction)."""
    return BudgetReservationRepository(session)


def get_create_budget_use_case(
    repo: Annotated[
        BudgetRepository,
        Depends(get_budget_repository_transactional),
    ],
) -> CreateBudgetUseCase:
    """Create budget use case (transactional)."""
    return CreateBudgetUseCase(repo)


def get_list_budgets_use_case(
    repo: Annotated[BudgetRepository, Depends(get_budget_repository)],
) -> ListBudgetsUseCase:
    """List budgets use case."""
    return ListBudgetsUseCase(repo)


def get_create_budget_reservation_use_case(
    reservation_repo: Annotated[
        BudgetReservationRepository,
        Depends(get_budget_reservation_repository_transactional),
    ],
    budget_repo: Annotated[BudgetRepository, Depends(get_budget_repository)],
    lpo_repo: Annotated[LpoRepository, Depends(get_lpo_repository)],
) -> CreateBudgetReservationUseCase:
    """Create budget reservation use case (transactional)."""
    return CreateBudgetReservationUseCase(reservation_repo, budget_repo, lpo_repo)


def get_list_budget_reservations_by_budget_use_case(
    repo: Annotated[
        BudgetReservationRepository,
        Depends(get_budget_reservation_repository),
    ],
) -> ListBudgetReservationsByBudgetUseCase:
    """List budget reservations by budget use case."""
    return ListBudgetReservationsByBudgetUseCase(repo)


async def get_claim_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> ClaimRepository:
    """Claim repository for read operations."""
    return ClaimRepository(session)


async def get_claim_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> ClaimRepository:
    """Claim repository for write operations (same transaction)."""
    return ClaimRepository(session)


def get_create_claim_use_case(
    claim_repo: Annotated[
        ClaimRepository,
        Depends(get_claim_repository_transactional),
    ],
    lpo_repo: Annotated[LpoRepository, Depends(get_lpo_repository)],
) -> CreateClaimUseCase:
    """Create claim use case (transactional)."""
    return CreateClaimUseCase(claim_repo, lpo_repo)


def get_list_claims_by_lpo_use_case(
    repo: Annotated[ClaimRepository, Depends(get_claim_repository)],
) -> ListClaimsByLpoUseCase:
    """List claims by LPO use case."""
    return ListClaimsByLpoUseCase(repo)


async def get_audit_log_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> AuditLogRepository:
    """Audit log repository for read operations."""
    return AuditLogRepository(session)


async def get_audit_log_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> AuditLogRepository:
    """Audit log repository for write operations (same transaction)."""
    return AuditLogRepository(session)


def get_record_audit_event_use_case(
    repo: Annotated[
        AuditLogRepository,
        Depends(get_audit_log_repository_transactional),
    ],
) -> RecordAuditEventUseCase:
    """Record audit event use case (transactional)."""
    return RecordAuditEventUseCase(repo)


def get_list_audit_log_use_case(
    repo: Annotated[AuditLogRepository, Depends(get_audit_log_repository)],
) -> ListAuditLogUseCase:
    """List audit log use case."""
    return ListAuditLogUseCase(repo)
