"""Composition root: all FastAPI Depends for DB, repos, and use cases.

Routes must use only Depends(get_*) from this module. No manual
instantiation of repositories or services in endpoint modules.
"""

from typing import Annotated

from fastapi import Depends, Request
from fastapi.exceptions import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.user import UserResult

from app.application.use_cases.audit_log import (
    ListAuditLogUseCase,
    RecordAuditEventUseCase,
)
from app.application.use_cases.budget import (
    CreateBudgetConsumptionUseCase,
    CreateBudgetReservationUseCase,
    CreateBudgetUseCase,
    CreateCostTrackingBreakdownUseCase,
    ListBudgetConsumptionsByBudgetUseCase,
    ListBudgetReservationsByBudgetUseCase,
    ListBudgetsUseCase,
    ListCostTrackingBreakdownUseCase,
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
from app.application.use_cases.purchase_request_line import (
    CreatePurchaseRequestLineUseCase,
    ListPurchaseRequestLinesUseCase,
    UpdatePurchaseRequestLineUseCase,
)
from app.application.use_cases.approval import (
    CreateApprovalUseCase,
    ListApprovalsUseCase,
)
from app.application.use_cases.purchase_order import (
    CreatePurchaseOrderUseCase,
    CreatePurchaseOrderLineUseCase,
    ListPurchaseOrdersUseCase,
    ListPurchaseOrderLinesUseCase,
    UpdatePurchaseOrderUseCase,
    UpdatePurchaseOrderLineUseCase,
)
from app.application.use_cases.goods_receipt import (
    CreateGoodsReceiptUseCase,
    ListGoodsReceiptsUseCase,
)
from app.application.use_cases.procurement_invoice import (
    CreateProcurementInvoiceUseCase,
    CreateProcurementPaymentUseCase,
    ListProcurementInvoicesUseCase,
    ListProcurementPaymentsUseCase,
    UpdateProcurementInvoiceUseCase,
)
from app.application.use_cases.quotation import (
    CreateQuotationUseCase,
    ListQuotationsByPurchaseRequestUseCase,
    UpdateQuotationStatusUseCase,
)
from app.application.use_cases.auth import (
    GetCurrentUserUseCase,
    LoginWithAzureUseCase,
    LoginWithPasswordUseCase,
    LogoutAllUseCase,
    LogoutUseCase,
)
from app.application.use_cases.supplier import (
    CreateSupplierUseCase,
    ListSuppliersUseCase,
    UpdateSupplierUseCase,
)
from app.application.use_cases.branch import (
    CreateBranchUseCase,
    ListBranchesUseCase,
    UpdateBranchUseCase,
)
from app.application.use_cases.cost_center import (
    CreateCostCenterUseCase,
    ListCostCentersUseCase,
    UpdateCostCenterUseCase,
)
from app.application.use_cases.asset_category import (
    CreateAssetCategoryUseCase,
    ListAssetCategoriesUseCase,
    UpdateAssetCategoryUseCase,
)
from app.application.use_cases.currency import ListCurrenciesUseCase
from app.application.use_cases.tag_scheme import (
    CreateTagSchemeUseCase,
    ListTagSchemesUseCase,
    UpdateTagSchemeUseCase,
)
from app.application.use_cases.asset import (
    CreateAssetDepreciationScheduleUseCase,
    CreateAssetUseCase,
    CreateAssetValuationHistoryUseCase,
    ListAssetAssignmentHistoryUseCase,
    ListAssetDepreciationScheduleUseCase,
    ListAssetStatusHistoryUseCase,
    ListAssetValuationHistoryUseCase,
    ListAssetsUseCase,
    UpdateAssetUseCase,
)
from app.application.use_cases.vendor import (
    CreateVendorUseCase,
    ListVendorsUseCase,
    UpdateVendorUseCase,
)
from app.application.use_cases.spare_part import (
    CreateSparePartUseCase,
    ListSparePartsUseCase,
    UpdateSparePartUseCase,
)
from app.application.use_cases.fault_report import (
    CreateFaultReportUseCase,
    ListFaultReportsUseCase,
    UpdateFaultReportUseCase,
)
from app.application.use_cases.repair_order import (
    CreateRepairOrderUseCase,
    CreateRepairSparePartUsageUseCase,
    ListRepairOrderStatusHistoryUseCase,
    ListRepairOrdersUseCase,
    ListRepairSparePartUsageUseCase,
    UpdateRepairOrderUseCase,
)
from app.application.use_cases.warranty import (
    CreateWarrantyUseCase,
    ListWarrantiesUseCase,
    UpdateWarrantyUseCase,
)
from app.application.use_cases.insurance_policy import (
    CreateInsurancePolicyAssetUseCase,
    CreateInsurancePolicyEndorsementUseCase,
    CreateInsurancePolicyUseCase,
    GetInsurancePolicyUseCase,
    ListInsurancePoliciesUseCase,
    ListInsurancePolicyAssetsUseCase,
    ListInsurancePolicyEndorsementsUseCase,
    UpdateInsurancePolicyUseCase,
)
from app.application.use_cases.insurance_claim import (
    CreateInsuranceClaimPayoutUseCase,
    CreateInsuranceClaimUseCase,
    GetInsuranceClaimUseCase,
    ListInsuranceClaimsUseCase,
    ListInsuranceClaimPayoutsUseCase,
    UpdateInsuranceClaimUseCase,
)
from app.application.use_cases.compliance_check import (
    CreateComplianceCheckUseCase,
    ListComplianceChecksUseCase,
)
from app.application.use_cases.vendor_contract import (
    CreateVendorContractSLAUseCase,
    CreateVendorContractUseCase,
    GetVendorContractUseCase,
    ListVendorContractSLAsUseCase,
    ListVendorContractsUseCase,
    UpdateVendorContractUseCase,
)
from app.application.use_cases.vendor_sla_instance import (
    CreateVendorSLAInstanceUseCase,
    ListVendorSLAInstancesUseCase,
)
from app.application.use_cases.vendor_performance_metric import (
    CreateVendorPerformanceMetricUseCase,
    ListVendorPerformanceMetricsUseCase,
)
from app.core.config import Settings, get_settings
from app.infrastructure.auth import AzureOAuthClient, PasswordHasher, SessionStore
from app.infrastructure.persistence.database import get_db, get_db_transactional
from app.infrastructure.persistence.repositories.audit_log_repo import AuditLogRepository
from app.infrastructure.persistence.repositories.budget_repo import (
    BudgetRepository,
    BudgetReservationRepository,
)
from app.infrastructure.persistence.repositories.budget_consumption_repo import (
    BudgetConsumptionRepository,
)
from app.infrastructure.persistence.repositories.cost_tracking_breakdown_repo import (
    CostTrackingBreakdownRepository,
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
from app.infrastructure.persistence.repositories.purchase_request_line_repo import (
    PurchaseRequestLineRepository,
)
from app.infrastructure.persistence.repositories.approval_repo import ApprovalRepository
from app.infrastructure.persistence.repositories.purchase_order_repo import (
    PurchaseOrderRepository,
)
from app.infrastructure.persistence.repositories.goods_receipt_repo import (
    GoodsReceiptRepository,
)
from app.infrastructure.persistence.repositories.procurement_invoice_repo import (
    ProcurementInvoiceRepository as ProcurementInvoiceRepositoryImpl,
)
from app.infrastructure.persistence.repositories.procurement_payment_repo import (
    ProcurementPaymentRepository,
)
from app.infrastructure.persistence.repositories.quotation_repo import QuotationRepository
from app.infrastructure.persistence.repositories.supplier_repo import SupplierRepository
from app.infrastructure.persistence.repositories.branch_repo import BranchRepository
from app.infrastructure.persistence.repositories.cost_center_repo import (
    CostCenterRepository,
)
from app.infrastructure.persistence.repositories.asset_category_repo import (
    AssetCategoryRepository,
)
from app.infrastructure.persistence.repositories.currency_repo import (
    CurrencyRepository,
)
from app.infrastructure.persistence.repositories.tag_scheme_repo import (
    TagSchemeRepository,
)
from app.infrastructure.persistence.repositories.asset_repo import AssetRepository
from app.infrastructure.persistence.repositories.vendor_repo import VendorRepository
from app.infrastructure.persistence.repositories.spare_part_repo import (
    SparePartRepository,
)
from app.infrastructure.persistence.repositories.fault_report_repo import (
    FaultReportRepository,
)
from app.infrastructure.persistence.repositories.repair_order_repo import (
    RepairOrderRepository,
)
from app.infrastructure.persistence.repositories.warranty_repo import WarrantyRepository
from app.infrastructure.persistence.repositories.insurance_policy_repo import (
    InsurancePolicyRepository,
)
from app.infrastructure.persistence.repositories.insurance_claim_repo import (
    InsuranceClaimRepository,
)
from app.infrastructure.persistence.repositories.compliance_check_repo import (
    ComplianceCheckRepository,
)
from app.infrastructure.persistence.repositories.vendor_contract_repo import (
    VendorContractRepository,
)
from app.infrastructure.persistence.repositories.vendor_sla_instance_repo import (
    VendorSLAInstanceRepository,
)
from app.infrastructure.persistence.repositories.vendor_performance_metric_repo import (
    VendorPerformanceMetricRepository,
)
from app.infrastructure.persistence.repositories.user_repo import UserRepository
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
    "get_update_supplier_use_case",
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
    "get_user_repository",
    "get_user_repository_transactional",
    "get_session_store",
    "get_session_store_transactional",
    "get_password_hasher",
    "get_login_with_password_use_case",
    "get_get_current_user_use_case",
    "get_logout_use_case",
    "get_azure_oauth_client",
    "get_login_with_azure_use_case",
    "get_current_user_required",
    "get_logout_all_use_case",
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


def get_update_supplier_use_case(
    repo: Annotated[
        SupplierRepository,
        Depends(get_supplier_repository_transactional),
    ],
) -> UpdateSupplierUseCase:
    """Update supplier use case (transactional)."""
    return UpdateSupplierUseCase(repo)


async def get_branch_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> BranchRepository:
    """Branch repository for read operations."""
    return BranchRepository(session)


async def get_branch_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> BranchRepository:
    """Branch repository for write operations."""
    return BranchRepository(session)


def get_create_branch_use_case(
    repo: Annotated[BranchRepository, Depends(get_branch_repository_transactional)],
) -> CreateBranchUseCase:
    return CreateBranchUseCase(repo)


def get_list_branches_use_case(
    repo: Annotated[BranchRepository, Depends(get_branch_repository)],
) -> ListBranchesUseCase:
    return ListBranchesUseCase(repo)


def get_update_branch_use_case(
    repo: Annotated[BranchRepository, Depends(get_branch_repository_transactional)],
) -> UpdateBranchUseCase:
    return UpdateBranchUseCase(repo)


async def get_cost_center_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> CostCenterRepository:
    """Cost center repository for read operations."""
    return CostCenterRepository(session)


async def get_cost_center_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> CostCenterRepository:
    """Cost center repository for write operations."""
    return CostCenterRepository(session)


def get_create_cost_center_use_case(
    repo: Annotated[
        CostCenterRepository, Depends(get_cost_center_repository_transactional)
    ],
) -> CreateCostCenterUseCase:
    return CreateCostCenterUseCase(repo)


def get_list_cost_centers_use_case(
    repo: Annotated[CostCenterRepository, Depends(get_cost_center_repository)],
) -> ListCostCentersUseCase:
    return ListCostCentersUseCase(repo)


def get_update_cost_center_use_case(
    repo: Annotated[
        CostCenterRepository, Depends(get_cost_center_repository_transactional)
    ],
) -> UpdateCostCenterUseCase:
    return UpdateCostCenterUseCase(repo)


async def get_asset_category_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> AssetCategoryRepository:
    """Asset category repository for read operations."""
    return AssetCategoryRepository(session)


async def get_asset_category_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> AssetCategoryRepository:
    """Asset category repository for write operations."""
    return AssetCategoryRepository(session)


def get_create_asset_category_use_case(
    repo: Annotated[
        AssetCategoryRepository,
        Depends(get_asset_category_repository_transactional),
    ],
) -> CreateAssetCategoryUseCase:
    return CreateAssetCategoryUseCase(repo)


def get_list_asset_categories_use_case(
    repo: Annotated[AssetCategoryRepository, Depends(get_asset_category_repository)],
) -> ListAssetCategoriesUseCase:
    return ListAssetCategoriesUseCase(repo)


def get_update_asset_category_use_case(
    repo: Annotated[
        AssetCategoryRepository,
        Depends(get_asset_category_repository_transactional),
    ],
) -> UpdateAssetCategoryUseCase:
    return UpdateAssetCategoryUseCase(repo)


async def get_currency_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> CurrencyRepository:
    """Currency repository (read-only)."""
    return CurrencyRepository(session)


def get_list_currencies_use_case(
    repo: Annotated[CurrencyRepository, Depends(get_currency_repository)],
) -> ListCurrenciesUseCase:
    return ListCurrenciesUseCase(repo)


async def get_tag_scheme_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> TagSchemeRepository:
    """Tag scheme repository for read operations."""
    return TagSchemeRepository(session)


async def get_tag_scheme_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> TagSchemeRepository:
    """Tag scheme repository for write operations."""
    return TagSchemeRepository(session)


def get_create_tag_scheme_use_case(
    repo: Annotated[
        TagSchemeRepository, Depends(get_tag_scheme_repository_transactional)
    ],
) -> CreateTagSchemeUseCase:
    return CreateTagSchemeUseCase(repo)


def get_list_tag_schemes_use_case(
    repo: Annotated[TagSchemeRepository, Depends(get_tag_scheme_repository)],
) -> ListTagSchemesUseCase:
    return ListTagSchemesUseCase(repo)


def get_update_tag_scheme_use_case(
    repo: Annotated[
        TagSchemeRepository, Depends(get_tag_scheme_repository_transactional)
    ],
) -> UpdateTagSchemeUseCase:
    return UpdateTagSchemeUseCase(repo)


async def get_asset_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> AssetRepository:
    """Asset repository for read operations."""
    return AssetRepository(session)


async def get_asset_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> AssetRepository:
    """Asset repository for write operations."""
    return AssetRepository(session)


def get_create_asset_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository_transactional)],
) -> CreateAssetUseCase:
    return CreateAssetUseCase(repo)


def get_list_assets_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository)],
) -> ListAssetsUseCase:
    return ListAssetsUseCase(repo)


def get_update_asset_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository_transactional)],
) -> UpdateAssetUseCase:
    return UpdateAssetUseCase(repo)


def get_list_asset_status_history_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository)],
) -> ListAssetStatusHistoryUseCase:
    return ListAssetStatusHistoryUseCase(repo)


def get_list_asset_assignment_history_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository)],
) -> ListAssetAssignmentHistoryUseCase:
    return ListAssetAssignmentHistoryUseCase(repo)


def get_list_asset_depreciation_schedule_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository)],
) -> ListAssetDepreciationScheduleUseCase:
    return ListAssetDepreciationScheduleUseCase(repo)


def get_list_asset_valuation_history_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository)],
) -> ListAssetValuationHistoryUseCase:
    return ListAssetValuationHistoryUseCase(repo)


def get_create_asset_depreciation_schedule_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository_transactional)],
) -> CreateAssetDepreciationScheduleUseCase:
    return CreateAssetDepreciationScheduleUseCase(repo)


def get_create_asset_valuation_history_use_case(
    repo: Annotated[AssetRepository, Depends(get_asset_repository_transactional)],
) -> CreateAssetValuationHistoryUseCase:
    return CreateAssetValuationHistoryUseCase(repo)


async def get_vendor_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> VendorRepository:
    """Vendor repository for read operations."""
    return VendorRepository(session)


async def get_vendor_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> VendorRepository:
    """Vendor repository for write operations."""
    return VendorRepository(session)


def get_create_vendor_use_case(
    repo: Annotated[VendorRepository, Depends(get_vendor_repository_transactional)],
) -> CreateVendorUseCase:
    return CreateVendorUseCase(repo)


def get_list_vendors_use_case(
    repo: Annotated[VendorRepository, Depends(get_vendor_repository)],
) -> ListVendorsUseCase:
    return ListVendorsUseCase(repo)


def get_update_vendor_use_case(
    repo: Annotated[VendorRepository, Depends(get_vendor_repository_transactional)],
) -> UpdateVendorUseCase:
    return UpdateVendorUseCase(repo)


# ----- Spare part -----
async def get_spare_part_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> SparePartRepository:
    return SparePartRepository(session)


async def get_spare_part_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> SparePartRepository:
    return SparePartRepository(session)


def get_create_spare_part_use_case(
    repo: Annotated[SparePartRepository, Depends(get_spare_part_repository_transactional)],
) -> CreateSparePartUseCase:
    return CreateSparePartUseCase(repo)


def get_list_spare_parts_use_case(
    repo: Annotated[SparePartRepository, Depends(get_spare_part_repository)],
) -> ListSparePartsUseCase:
    return ListSparePartsUseCase(repo)


def get_update_spare_part_use_case(
    repo: Annotated[SparePartRepository, Depends(get_spare_part_repository_transactional)],
) -> UpdateSparePartUseCase:
    return UpdateSparePartUseCase(repo)


# ----- Fault report -----
async def get_fault_report_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> FaultReportRepository:
    return FaultReportRepository(session)


async def get_fault_report_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> FaultReportRepository:
    return FaultReportRepository(session)


def get_create_fault_report_use_case(
    repo: Annotated[FaultReportRepository, Depends(get_fault_report_repository_transactional)],
) -> CreateFaultReportUseCase:
    return CreateFaultReportUseCase(repo)


def get_list_fault_reports_use_case(
    repo: Annotated[FaultReportRepository, Depends(get_fault_report_repository)],
) -> ListFaultReportsUseCase:
    return ListFaultReportsUseCase(repo)


def get_update_fault_report_use_case(
    repo: Annotated[FaultReportRepository, Depends(get_fault_report_repository_transactional)],
) -> UpdateFaultReportUseCase:
    return UpdateFaultReportUseCase(repo)


# ----- Repair order -----
async def get_repair_order_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> RepairOrderRepository:
    return RepairOrderRepository(session)


async def get_repair_order_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> RepairOrderRepository:
    return RepairOrderRepository(session)


def get_create_repair_order_use_case(
    repo: Annotated[RepairOrderRepository, Depends(get_repair_order_repository_transactional)],
) -> CreateRepairOrderUseCase:
    return CreateRepairOrderUseCase(repo)


def get_list_repair_orders_use_case(
    repo: Annotated[RepairOrderRepository, Depends(get_repair_order_repository)],
) -> ListRepairOrdersUseCase:
    return ListRepairOrdersUseCase(repo)


def get_update_repair_order_use_case(
    repo: Annotated[RepairOrderRepository, Depends(get_repair_order_repository_transactional)],
) -> UpdateRepairOrderUseCase:
    return UpdateRepairOrderUseCase(repo)


def get_list_repair_order_status_history_use_case(
    repo: Annotated[RepairOrderRepository, Depends(get_repair_order_repository)],
) -> ListRepairOrderStatusHistoryUseCase:
    return ListRepairOrderStatusHistoryUseCase(repo)


def get_list_repair_spare_part_usage_use_case(
    repo: Annotated[RepairOrderRepository, Depends(get_repair_order_repository)],
) -> ListRepairSparePartUsageUseCase:
    return ListRepairSparePartUsageUseCase(repo)


def get_create_repair_spare_part_usage_use_case(
    repo: Annotated[RepairOrderRepository, Depends(get_repair_order_repository_transactional)],
) -> CreateRepairSparePartUsageUseCase:
    return CreateRepairSparePartUsageUseCase(repo)


# ----- Warranty -----
async def get_warranty_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> WarrantyRepository:
    return WarrantyRepository(session)


async def get_warranty_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> WarrantyRepository:
    return WarrantyRepository(session)


def get_create_warranty_use_case(
    repo: Annotated[WarrantyRepository, Depends(get_warranty_repository_transactional)],
) -> CreateWarrantyUseCase:
    return CreateWarrantyUseCase(repo)


def get_list_warranties_use_case(
    repo: Annotated[WarrantyRepository, Depends(get_warranty_repository)],
) -> ListWarrantiesUseCase:
    return ListWarrantiesUseCase(repo)


def get_update_warranty_use_case(
    repo: Annotated[WarrantyRepository, Depends(get_warranty_repository_transactional)],
) -> UpdateWarrantyUseCase:
    return UpdateWarrantyUseCase(repo)


# ----- Insurance policy -----
async def get_insurance_policy_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> InsurancePolicyRepository:
    return InsurancePolicyRepository(session)


async def get_insurance_policy_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> InsurancePolicyRepository:
    return InsurancePolicyRepository(session)


def get_list_insurance_policies_use_case(
    repo: Annotated[
        InsurancePolicyRepository, Depends(get_insurance_policy_repository)
    ],
) -> ListInsurancePoliciesUseCase:
    return ListInsurancePoliciesUseCase(repo)


def get_create_insurance_policy_use_case(
    repo: Annotated[
        InsurancePolicyRepository,
        Depends(get_insurance_policy_repository_transactional),
    ],
) -> CreateInsurancePolicyUseCase:
    return CreateInsurancePolicyUseCase(repo)


def get_get_insurance_policy_use_case(
    repo: Annotated[
        InsurancePolicyRepository, Depends(get_insurance_policy_repository)
    ],
) -> GetInsurancePolicyUseCase:
    return GetInsurancePolicyUseCase(repo)


def get_update_insurance_policy_use_case(
    repo: Annotated[
        InsurancePolicyRepository,
        Depends(get_insurance_policy_repository_transactional),
    ],
) -> UpdateInsurancePolicyUseCase:
    return UpdateInsurancePolicyUseCase(repo)


def get_list_insurance_policy_assets_use_case(
    repo: Annotated[
        InsurancePolicyRepository, Depends(get_insurance_policy_repository)
    ],
) -> ListInsurancePolicyAssetsUseCase:
    return ListInsurancePolicyAssetsUseCase(repo)


def get_create_insurance_policy_asset_use_case(
    repo: Annotated[
        InsurancePolicyRepository,
        Depends(get_insurance_policy_repository_transactional),
    ],
) -> CreateInsurancePolicyAssetUseCase:
    return CreateInsurancePolicyAssetUseCase(repo)


def get_list_insurance_policy_endorsements_use_case(
    repo: Annotated[
        InsurancePolicyRepository, Depends(get_insurance_policy_repository)
    ],
) -> ListInsurancePolicyEndorsementsUseCase:
    return ListInsurancePolicyEndorsementsUseCase(repo)


def get_create_insurance_policy_endorsement_use_case(
    repo: Annotated[
        InsurancePolicyRepository,
        Depends(get_insurance_policy_repository_transactional),
    ],
) -> CreateInsurancePolicyEndorsementUseCase:
    return CreateInsurancePolicyEndorsementUseCase(repo)


# ----- Insurance claim -----
async def get_insurance_claim_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> InsuranceClaimRepository:
    return InsuranceClaimRepository(session)


async def get_insurance_claim_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> InsuranceClaimRepository:
    return InsuranceClaimRepository(session)


def get_list_insurance_claims_use_case(
    repo: Annotated[
        InsuranceClaimRepository, Depends(get_insurance_claim_repository)
    ],
) -> ListInsuranceClaimsUseCase:
    return ListInsuranceClaimsUseCase(repo)


def get_create_insurance_claim_use_case(
    repo: Annotated[
        InsuranceClaimRepository,
        Depends(get_insurance_claim_repository_transactional),
    ],
) -> CreateInsuranceClaimUseCase:
    return CreateInsuranceClaimUseCase(repo)


def get_get_insurance_claim_use_case(
    repo: Annotated[
        InsuranceClaimRepository, Depends(get_insurance_claim_repository)
    ],
) -> GetInsuranceClaimUseCase:
    return GetInsuranceClaimUseCase(repo)


def get_update_insurance_claim_use_case(
    repo: Annotated[
        InsuranceClaimRepository,
        Depends(get_insurance_claim_repository_transactional),
    ],
) -> UpdateInsuranceClaimUseCase:
    return UpdateInsuranceClaimUseCase(repo)


def get_list_insurance_claim_payouts_use_case(
    repo: Annotated[
        InsuranceClaimRepository, Depends(get_insurance_claim_repository)
    ],
) -> ListInsuranceClaimPayoutsUseCase:
    return ListInsuranceClaimPayoutsUseCase(repo)


def get_create_insurance_claim_payout_use_case(
    repo: Annotated[
        InsuranceClaimRepository,
        Depends(get_insurance_claim_repository_transactional),
    ],
) -> CreateInsuranceClaimPayoutUseCase:
    return CreateInsuranceClaimPayoutUseCase(repo)


# ----- Compliance check -----
async def get_compliance_check_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> ComplianceCheckRepository:
    return ComplianceCheckRepository(session)


async def get_compliance_check_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> ComplianceCheckRepository:
    return ComplianceCheckRepository(session)


def get_list_compliance_checks_use_case(
    repo: Annotated[
        ComplianceCheckRepository, Depends(get_compliance_check_repository)
    ],
) -> ListComplianceChecksUseCase:
    return ListComplianceChecksUseCase(repo)


def get_create_compliance_check_use_case(
    repo: Annotated[
        ComplianceCheckRepository,
        Depends(get_compliance_check_repository_transactional),
    ],
) -> CreateComplianceCheckUseCase:
    return CreateComplianceCheckUseCase(repo)


# ----- Vendor contract -----
async def get_vendor_contract_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> VendorContractRepository:
    return VendorContractRepository(session)


async def get_vendor_contract_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> VendorContractRepository:
    return VendorContractRepository(session)


def get_list_vendor_contracts_use_case(
    repo: Annotated[
        VendorContractRepository, Depends(get_vendor_contract_repository)
    ],
) -> ListVendorContractsUseCase:
    return ListVendorContractsUseCase(repo)


def get_create_vendor_contract_use_case(
    repo: Annotated[
        VendorContractRepository,
        Depends(get_vendor_contract_repository_transactional),
    ],
) -> CreateVendorContractUseCase:
    return CreateVendorContractUseCase(repo)


def get_get_vendor_contract_use_case(
    repo: Annotated[
        VendorContractRepository, Depends(get_vendor_contract_repository)
    ],
) -> GetVendorContractUseCase:
    return GetVendorContractUseCase(repo)


def get_update_vendor_contract_use_case(
    repo: Annotated[
        VendorContractRepository,
        Depends(get_vendor_contract_repository_transactional),
    ],
) -> UpdateVendorContractUseCase:
    return UpdateVendorContractUseCase(repo)


def get_list_vendor_contract_slas_use_case(
    repo: Annotated[
        VendorContractRepository, Depends(get_vendor_contract_repository)
    ],
) -> ListVendorContractSLAsUseCase:
    return ListVendorContractSLAsUseCase(repo)


def get_create_vendor_contract_sla_use_case(
    repo: Annotated[
        VendorContractRepository,
        Depends(get_vendor_contract_repository_transactional),
    ],
) -> CreateVendorContractSLAUseCase:
    return CreateVendorContractSLAUseCase(repo)


# ----- Vendor SLA instance -----
async def get_vendor_sla_instance_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> VendorSLAInstanceRepository:
    return VendorSLAInstanceRepository(session)


async def get_vendor_sla_instance_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> VendorSLAInstanceRepository:
    return VendorSLAInstanceRepository(session)


def get_list_vendor_sla_instances_use_case(
    instance_repo: Annotated[
        VendorSLAInstanceRepository,
        Depends(get_vendor_sla_instance_repository),
    ],
    contract_repo: Annotated[
        VendorContractRepository, Depends(get_vendor_contract_repository)
    ],
) -> ListVendorSLAInstancesUseCase:
    return ListVendorSLAInstancesUseCase(instance_repo, contract_repo)


def get_create_vendor_sla_instance_use_case(
    instance_repo: Annotated[
        VendorSLAInstanceRepository,
        Depends(get_vendor_sla_instance_repository_transactional),
    ],
    contract_repo: Annotated[
        VendorContractRepository, Depends(get_vendor_contract_repository)
    ],
) -> CreateVendorSLAInstanceUseCase:
    return CreateVendorSLAInstanceUseCase(instance_repo, contract_repo)


# ----- Vendor performance metric -----
async def get_vendor_performance_metric_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> VendorPerformanceMetricRepository:
    return VendorPerformanceMetricRepository(session)


async def get_vendor_performance_metric_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> VendorPerformanceMetricRepository:
    return VendorPerformanceMetricRepository(session)


def get_list_vendor_performance_metrics_use_case(
    metric_repo: Annotated[
        VendorPerformanceMetricRepository,
        Depends(get_vendor_performance_metric_repository),
    ],
    vendor_repo: Annotated[VendorRepository, Depends(get_vendor_repository)],
) -> ListVendorPerformanceMetricsUseCase:
    return ListVendorPerformanceMetricsUseCase(metric_repo, vendor_repo)


def get_create_vendor_performance_metric_use_case(
    metric_repo: Annotated[
        VendorPerformanceMetricRepository,
        Depends(get_vendor_performance_metric_repository_transactional),
    ],
    vendor_repo: Annotated[VendorRepository, Depends(get_vendor_repository)],
) -> CreateVendorPerformanceMetricUseCase:
    return CreateVendorPerformanceMetricUseCase(metric_repo, vendor_repo)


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


# ----- Purchase request lines -----
async def get_purchase_request_line_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> PurchaseRequestLineRepository:
    return PurchaseRequestLineRepository(session)


async def get_purchase_request_line_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> PurchaseRequestLineRepository:
    return PurchaseRequestLineRepository(session)


def get_list_purchase_request_lines_use_case(
    repo: Annotated[
        PurchaseRequestLineRepository,
        Depends(get_purchase_request_line_repository),
    ],
) -> ListPurchaseRequestLinesUseCase:
    return ListPurchaseRequestLinesUseCase(repo)


def get_create_purchase_request_line_use_case(
    repo: Annotated[
        PurchaseRequestLineRepository,
        Depends(get_purchase_request_line_repository_transactional),
    ],
) -> CreatePurchaseRequestLineUseCase:
    return CreatePurchaseRequestLineUseCase(repo)


def get_update_purchase_request_line_use_case(
    repo: Annotated[
        PurchaseRequestLineRepository,
        Depends(get_purchase_request_line_repository_transactional),
    ],
) -> UpdatePurchaseRequestLineUseCase:
    return UpdatePurchaseRequestLineUseCase(repo)


# ----- Approvals -----
async def get_approval_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> ApprovalRepository:
    return ApprovalRepository(session)


async def get_approval_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> ApprovalRepository:
    return ApprovalRepository(session)


def get_list_approvals_use_case(
    repo: Annotated[ApprovalRepository, Depends(get_approval_repository)],
) -> ListApprovalsUseCase:
    return ListApprovalsUseCase(repo)


def get_create_approval_use_case(
    repo: Annotated[
        ApprovalRepository, Depends(get_approval_repository_transactional)
    ],
) -> CreateApprovalUseCase:
    return CreateApprovalUseCase(repo)


# ----- Purchase order -----
async def get_purchase_order_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> PurchaseOrderRepository:
    return PurchaseOrderRepository(session)


async def get_purchase_order_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> PurchaseOrderRepository:
    return PurchaseOrderRepository(session)


def get_list_purchase_orders_use_case(
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
) -> ListPurchaseOrdersUseCase:
    return ListPurchaseOrdersUseCase(repo)


def get_create_purchase_order_use_case(
    repo: Annotated[
        PurchaseOrderRepository, Depends(get_purchase_order_repository_transactional)
    ],
) -> CreatePurchaseOrderUseCase:
    return CreatePurchaseOrderUseCase(repo)


def get_update_purchase_order_use_case(
    repo: Annotated[
        PurchaseOrderRepository, Depends(get_purchase_order_repository_transactional)
    ],
) -> UpdatePurchaseOrderUseCase:
    return UpdatePurchaseOrderUseCase(repo)


def get_list_purchase_order_lines_use_case(
    repo: Annotated[PurchaseOrderRepository, Depends(get_purchase_order_repository)],
) -> ListPurchaseOrderLinesUseCase:
    return ListPurchaseOrderLinesUseCase(repo)


def get_create_purchase_order_line_use_case(
    repo: Annotated[
        PurchaseOrderRepository, Depends(get_purchase_order_repository_transactional)
    ],
) -> CreatePurchaseOrderLineUseCase:
    return CreatePurchaseOrderLineUseCase(repo)


def get_update_purchase_order_line_use_case(
    repo: Annotated[
        PurchaseOrderRepository, Depends(get_purchase_order_repository_transactional)
    ],
) -> UpdatePurchaseOrderLineUseCase:
    return UpdatePurchaseOrderLineUseCase(repo)


# ----- Goods receipt -----
async def get_goods_receipt_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> GoodsReceiptRepository:
    return GoodsReceiptRepository(session)


async def get_goods_receipt_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> GoodsReceiptRepository:
    return GoodsReceiptRepository(session)


def get_list_goods_receipts_use_case(
    repo: Annotated[GoodsReceiptRepository, Depends(get_goods_receipt_repository)],
) -> ListGoodsReceiptsUseCase:
    return ListGoodsReceiptsUseCase(repo)


def get_create_goods_receipt_use_case(
    receipt_repo: Annotated[
        GoodsReceiptRepository, Depends(get_goods_receipt_repository_transactional)
    ],
    order_repo: Annotated[
        PurchaseOrderRepository, Depends(get_purchase_order_repository_transactional)
    ],
) -> CreateGoodsReceiptUseCase:
    return CreateGoodsReceiptUseCase(receipt_repo, order_repo)


# ----- Procurement invoice -----
async def get_procurement_invoice_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> ProcurementInvoiceRepositoryImpl:
    return ProcurementInvoiceRepositoryImpl(session)


async def get_procurement_invoice_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> ProcurementInvoiceRepositoryImpl:
    return ProcurementInvoiceRepositoryImpl(session)


def get_list_procurement_invoices_use_case(
    repo: Annotated[
        ProcurementInvoiceRepositoryImpl,
        Depends(get_procurement_invoice_repository),
    ],
) -> ListProcurementInvoicesUseCase:
    return ListProcurementInvoicesUseCase(repo)


def get_create_procurement_invoice_use_case(
    repo: Annotated[
        ProcurementInvoiceRepositoryImpl,
        Depends(get_procurement_invoice_repository_transactional),
    ],
) -> CreateProcurementInvoiceUseCase:
    return CreateProcurementInvoiceUseCase(repo)


def get_update_procurement_invoice_use_case(
    repo: Annotated[
        ProcurementInvoiceRepositoryImpl,
        Depends(get_procurement_invoice_repository_transactional),
    ],
) -> UpdateProcurementInvoiceUseCase:
    return UpdateProcurementInvoiceUseCase(repo)


async def get_procurement_payment_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> ProcurementPaymentRepository:
    return ProcurementPaymentRepository(session)


async def get_procurement_payment_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> ProcurementPaymentRepository:
    return ProcurementPaymentRepository(session)


def get_list_procurement_payments_use_case(
    repo: Annotated[
        ProcurementPaymentRepository,
        Depends(get_procurement_payment_repository),
    ],
) -> ListProcurementPaymentsUseCase:
    return ListProcurementPaymentsUseCase(repo)


def get_create_procurement_payment_use_case(
    payment_repo: Annotated[
        ProcurementPaymentRepository,
        Depends(get_procurement_payment_repository_transactional),
    ],
    invoice_repo: Annotated[
        ProcurementInvoiceRepositoryImpl,
        Depends(get_procurement_invoice_repository_transactional),
    ],
) -> CreateProcurementPaymentUseCase:
    return CreateProcurementPaymentUseCase(payment_repo, invoice_repo)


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


async def get_domain_event_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> DomainEventRepository:
    """Domain event repository (same transaction as aggregate updates)."""
    return DomainEventRepository(session)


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


async def get_budget_consumption_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> BudgetConsumptionRepository:
    return BudgetConsumptionRepository(session)


async def get_budget_consumption_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> BudgetConsumptionRepository:
    return BudgetConsumptionRepository(session)


def get_list_budget_consumptions_by_budget_use_case(
    consumption_repo: Annotated[
        BudgetConsumptionRepository,
        Depends(get_budget_consumption_repository),
    ],
    budget_repo: Annotated[BudgetRepository, Depends(get_budget_repository)],
) -> ListBudgetConsumptionsByBudgetUseCase:
    return ListBudgetConsumptionsByBudgetUseCase(consumption_repo, budget_repo)


def get_create_budget_consumption_use_case(
    consumption_repo: Annotated[
        BudgetConsumptionRepository,
        Depends(get_budget_consumption_repository_transactional),
    ],
    budget_repo: Annotated[
        BudgetRepository, Depends(get_budget_repository)
    ],
) -> CreateBudgetConsumptionUseCase:
    return CreateBudgetConsumptionUseCase(consumption_repo, budget_repo)


async def get_cost_tracking_breakdown_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> CostTrackingBreakdownRepository:
    return CostTrackingBreakdownRepository(session)


async def get_cost_tracking_breakdown_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> CostTrackingBreakdownRepository:
    return CostTrackingBreakdownRepository(session)


def get_list_cost_tracking_breakdown_use_case(
    repo: Annotated[
        CostTrackingBreakdownRepository,
        Depends(get_cost_tracking_breakdown_repository),
    ],
) -> ListCostTrackingBreakdownUseCase:
    return ListCostTrackingBreakdownUseCase(repo)


def get_create_cost_tracking_breakdown_use_case(
    repo: Annotated[
        CostTrackingBreakdownRepository,
        Depends(get_cost_tracking_breakdown_repository_transactional),
    ],
) -> CreateCostTrackingBreakdownUseCase:
    return CreateCostTrackingBreakdownUseCase(repo)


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


async def get_user_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> UserRepository:
    """User repository for read operations."""
    return UserRepository(session)


async def get_user_repository_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
) -> UserRepository:
    """User repository for write operations (same transaction)."""
    return UserRepository(session)


def get_password_hasher() -> PasswordHasher:
    """Password hasher (stateless)."""
    return PasswordHasher()


async def get_session_store(
    session: Annotated[AsyncSession, Depends(get_db)],
    settings: Annotated[Settings, Depends(get_settings_dep)],
) -> SessionStore:
    """Session store for read operations (e.g. GET /me)."""
    return SessionStore(session, ttl_seconds=settings.session_ttl_seconds)


async def get_session_store_transactional(
    session: Annotated[AsyncSession, Depends(get_db_transactional)],
    settings: Annotated[Settings, Depends(get_settings_dep)],
) -> SessionStore:
    """Session store for write operations (login, logout)."""
    return SessionStore(session, ttl_seconds=settings.session_ttl_seconds)


def get_login_with_password_use_case(
    user_repo: Annotated[UserRepository, Depends(get_user_repository_transactional)],
    password_hasher: Annotated[PasswordHasher, Depends(get_password_hasher)],
    session_store: Annotated[SessionStore, Depends(get_session_store_transactional)],
    audit_repo: Annotated[
        AuditLogRepository,
        Depends(get_audit_log_repository_transactional),
    ],
    settings: Annotated[Settings, Depends(get_settings_dep)],
) -> LoginWithPasswordUseCase:
    """Login with password use case (transactional)."""
    return LoginWithPasswordUseCase(
        user_repo=user_repo,
        password_hasher=password_hasher,
        session_store=session_store,
        audit_repo=audit_repo,
        max_failed_logins=settings.max_failed_logins,
        lockout_minutes=settings.lockout_minutes,
    )


def get_get_current_user_use_case(
    session_store: Annotated[SessionStore, Depends(get_session_store)],
    user_repo: Annotated[UserRepository, Depends(get_user_repository)],
    settings: Annotated[Settings, Depends(get_settings_dep)],
) -> GetCurrentUserUseCase:
    """Get current user from session use case."""
    return GetCurrentUserUseCase(
        session_store=session_store,
        user_repo=user_repo,
        sliding_expiry=settings.session_sliding_expiry,
    )


def get_logout_use_case(
    session_store: Annotated[SessionStore, Depends(get_session_store_transactional)],
    audit_repo: Annotated[
        AuditLogRepository,
        Depends(get_audit_log_repository_transactional),
    ],
) -> LogoutUseCase:
    """Logout use case (transactional)."""
    return LogoutUseCase(session_store=session_store, audit_repo=audit_repo)


def get_azure_oauth_client(
    settings: Annotated[Settings, Depends(get_settings_dep)],
) -> AzureOAuthClient | None:
    """Azure OAuth client when Azure SSO is enabled and configured."""
    if not settings.azure_enabled or not settings.azure_tenant_id or not settings.azure_client_id:
        return None
    if not settings.azure_client_secret or not settings.azure_redirect_uri:
        return None
    return AzureOAuthClient(settings)


def get_login_with_azure_use_case(
    azure_client: Annotated[AzureOAuthClient | None, Depends(get_azure_oauth_client)],
    user_repo: Annotated[UserRepository, Depends(get_user_repository_transactional)],
    session_store: Annotated[SessionStore, Depends(get_session_store_transactional)],
    audit_repo: Annotated[
        AuditLogRepository,
        Depends(get_audit_log_repository_transactional),
    ],
) -> LoginWithAzureUseCase | None:
    """Login with Azure use case when Azure is enabled. None otherwise."""
    if azure_client is None:
        return None
    return LoginWithAzureUseCase(
        azure_client=azure_client,
        user_repo=user_repo,
        session_store=session_store,
        audit_repo=audit_repo,
    )


async def get_current_user_required(
    request: Request,
    use_case: Annotated[GetCurrentUserUseCase, Depends(get_get_current_user_use_case)],
    settings: Annotated[Settings, Depends(get_settings_dep)],
) -> UserResult:
    """Return current user or raise 401. Use for protected routes."""
    token = request.cookies.get(settings.session_cookie_name)
    user = await use_case.execute(token)
    if user is None:
        raise HTTPException(status_code=401, detail="Authentication required")
    return user


def get_logout_all_use_case(
    session_store: Annotated[SessionStore, Depends(get_session_store_transactional)],
    audit_repo: Annotated[
        AuditLogRepository,
        Depends(get_audit_log_repository_transactional),
    ],
) -> LogoutAllUseCase:
    """Logout from all sessions use case (transactional)."""
    return LogoutAllUseCase(session_store=session_store, audit_repo=audit_repo)
