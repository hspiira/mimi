"""Repository interfaces (ports). Protocols only; no concrete infra."""

from __future__ import annotations

from datetime import datetime
from typing import Protocol

from app.application.dtos.asset import (
    AssetAssignmentHistoryResult,
    AssetCreate,
    AssetDepreciationScheduleCreate,
    AssetDepreciationScheduleResult,
    AssetResult,
    AssetStatusHistoryResult,
    AssetUpdate,
    AssetValuationHistoryCreate,
    AssetValuationHistoryResult,
)
from app.application.dtos.asset_category import (
    AssetCategoryCreate,
    AssetCategoryResult,
    AssetCategoryUpdate,
)
from app.application.dtos.audit_log import AuditLogEntry
from app.application.dtos.branch import BranchCreate, BranchResult, BranchUpdate
from app.application.dtos.budget import (
    BudgetConsumptionCreate,
    BudgetConsumptionResult,
    BudgetCreate,
    BudgetReservationCreate,
    BudgetReservationResult,
    BudgetResult,
    CostTrackingBreakdownCreate,
    CostTrackingBreakdownResult,
)
from app.application.dtos.claim import ClaimCreate, ClaimResult
from app.application.dtos.cost_center import (
    CostCenterCreate,
    CostCenterResult,
    CostCenterUpdate,
)
from app.application.dtos.currency import CurrencyResult
from app.application.dtos.tag_scheme import (
    TagSchemeCreate,
    TagSchemeResult,
    TagSchemeUpdate,
)
from app.application.dtos.delivery_note import DeliveryNoteCreate, DeliveryNoteResult
from app.application.dtos.invoice import InvoiceCreate, InvoiceResult
from app.application.dtos.lpo import LpoResult
from app.application.dtos.payment import PaymentCreate, PaymentResult
from app.application.dtos.purchase_request import (
    ApprovalCreate,
    ApprovalResult,
    PurchaseRequestCreate,
    PurchaseRequestLineCreate,
    PurchaseRequestLineResult,
    PurchaseRequestLineUpdate,
    PurchaseRequestResult,
)
from app.application.dtos.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderLineCreate,
    PurchaseOrderLineResult,
    PurchaseOrderLineUpdate,
    PurchaseOrderResult,
    PurchaseOrderUpdate,
)
from app.application.dtos.goods_receipt import GoodsReceiptCreate, GoodsReceiptResult
from app.application.dtos.procurement_invoice import (
    ProcurementInvoiceCreate,
    ProcurementInvoiceResult,
    ProcurementInvoiceUpdate,
    ProcurementPaymentCreate,
    ProcurementPaymentResult,
)
from app.application.dtos.quotation import QuotationCreate, QuotationResult
from app.application.dtos.supplier import (
    SupplierCreate,
    SupplierResult,
    SupplierUpdate,
)
from app.application.dtos.user import UserLoginData, UserResult
from app.application.dtos.vendor import VendorCreate, VendorResult, VendorUpdate
from app.application.dtos.fault_report import (
    FaultReportCreate,
    FaultReportResult,
    FaultReportUpdate,
)
from app.application.dtos.repair_order import (
    RepairOrderCreate,
    RepairOrderResult,
    RepairOrderStatusHistoryResult,
    RepairOrderUpdate,
    RepairSparePartUsageCreate,
    RepairSparePartUsageResult,
)
from app.application.dtos.spare_part import (
    SparePartCreate,
    SparePartResult,
    SparePartUpdate,
)
from app.application.dtos.warranty import WarrantyCreate, WarrantyResult, WarrantyUpdate
from app.application.dtos.insurance import (
    InsurancePolicyAssetCreate,
    InsurancePolicyAssetResult,
    InsurancePolicyCreate,
    InsurancePolicyResult,
    InsurancePolicyUpdate,
    InsuranceEndorsementCreate,
    InsuranceEndorsementResult,
    InsuranceClaimCreate,
    InsuranceClaimResult,
    InsuranceClaimUpdate,
    InsuranceClaimPayoutCreate,
    InsuranceClaimPayoutResult,
)
from app.application.dtos.compliance_check import (
    ComplianceCheckCreate,
    ComplianceCheckResult,
)
from app.application.dtos.vendor_contract import (
    VendorContractCreate,
    VendorContractResult,
    VendorContractUpdate,
    VendorSLACreate,
    VendorSLAResult,
    VendorSLAInstanceCreate,
    VendorSLAInstanceResult,
    VendorPerformanceMetricCreate,
    VendorPerformanceMetricResult,
)
from app.domain.entities.budget import Budget as BudgetEntity
from app.domain.entities.claim import Claim as ClaimEntity
from app.domain.entities.invoice import Invoice as InvoiceEntity
from app.domain.entities.lpo import Lpo as LpoEntity
from app.domain.entities.purchase_request import PurchaseRequest as PurchaseRequestEntity
from app.domain.entities.quotation import Quotation as QuotationEntity
from app.domain.events import DomainEvent
from app.domain.enums import PurchaseRequestStatus, QuotationStatus


class IDomainEventRepository(Protocol):
    """Protocol for domain event persistence (append-only, same transaction as aggregate)."""

    async def add(self, event: DomainEvent) -> None:
        """Persist a domain event. Must be called within the same transaction as aggregate update."""
        ...


class ISupplierRepository(Protocol):
    """Protocol for supplier repository."""

    async def get_by_id(self, id: str) -> SupplierResult | None:
        """Return supplier by id or None."""
        ...

    async def list(self) -> list[SupplierResult]:
        """Return all suppliers."""
        ...

    async def create(self, data: SupplierCreate) -> SupplierResult:
        """Create a supplier and return the result."""
        ...

    async def update(
        self, id: str, data: SupplierUpdate
    ) -> SupplierResult | None:
        """Update supplier by id; return updated result or None if not found."""
        ...


class IPurchaseRequestRepository(Protocol):
    """Protocol for purchase request repository."""

    async def get_by_id(self, id: str) -> PurchaseRequestResult | None:
        """Return purchase request by id or None."""
        ...

    async def list(self) -> list[PurchaseRequestResult]:
        """Return all purchase requests."""
        ...

    async def create(self, data: PurchaseRequestCreate) -> PurchaseRequestResult:
        """Create a purchase request (DRAFT)."""
        ...

    async def update_status(self, id: str, new_status: PurchaseRequestStatus) -> PurchaseRequestResult | None:
        """Update status; return updated result or None if not found."""
        ...

    async def get_entity_by_id(self, id: str) -> PurchaseRequestEntity | None:
        """Return purchase request as domain entity or None."""
        ...

    async def update_from_entity(self, entity: PurchaseRequestEntity) -> None:
        """Update persisted state from domain entity (e.g. after transition)."""
        ...


class IPurchaseRequestLineRepository(Protocol):
    """Protocol for purchase request line repository."""

    async def get_by_id(self, id: str) -> PurchaseRequestLineResult | None:
        """Return line by id or None."""
        ...

    async def list_by_purchase_request_id(
        self, purchase_request_id: str
    ) -> list[PurchaseRequestLineResult]:
        """Return all lines for a purchase request."""
        ...

    async def create(self, data: PurchaseRequestLineCreate) -> PurchaseRequestLineResult:
        """Create a line."""
        ...

    async def update(
        self, id: str, data: PurchaseRequestLineUpdate
    ) -> PurchaseRequestLineResult | None:
        """Update line by id; return updated result or None if not found."""
        ...


class IApprovalRepository(Protocol):
    """Protocol for approval repository."""

    async def list_by_approvable(
        self, approvable_type: str, approvable_id: str
    ) -> list[ApprovalResult]:
        """Return all approvals for an approvable entity."""
        ...

    async def create(self, data: ApprovalCreate) -> ApprovalResult:
        """Create an approval."""
        ...


class IPurchaseOrderRepository(Protocol):
    """Protocol for purchase order repository."""

    async def get_by_id(self, id: str) -> PurchaseOrderResult | None:
        """Return purchase order by id or None."""
        ...

    async def list(
        self,
        purchase_request_id: str | None = None,
        vendor_id: str | None = None,
    ) -> list[PurchaseOrderResult]:
        """Return POs, optionally filtered by purchase_request_id or vendor_id."""
        ...

    async def create(self, data: PurchaseOrderCreate) -> PurchaseOrderResult:
        """Create a purchase order."""
        ...

    async def update(
        self, id: str, data: PurchaseOrderUpdate
    ) -> PurchaseOrderResult | None:
        """Update PO by id; return updated result or None if not found."""
        ...

    async def list_lines(
        self, purchase_order_id: str
    ) -> list[PurchaseOrderLineResult]:
        """Return all lines for a purchase order."""
        ...

    async def get_line_by_id(self, line_id: str) -> PurchaseOrderLineResult | None:
        """Return line by id or None."""
        ...

    async def create_line(
        self, purchase_order_id: str, data: PurchaseOrderLineCreate
    ) -> PurchaseOrderLineResult:
        """Create a line on a purchase order."""
        ...

    async def update_line(
        self, line_id: str, data: PurchaseOrderLineUpdate
    ) -> PurchaseOrderLineResult | None:
        """Update line by id; return updated result or None if not found."""
        ...


class IGoodsReceiptRepository(Protocol):
    """Protocol for goods receipt repository."""

    async def get_by_id(self, id: str) -> GoodsReceiptResult | None:
        """Return goods receipt by id or None."""
        ...

    async def list_by_purchase_order_id(
        self, purchase_order_id: str
    ) -> list[GoodsReceiptResult]:
        """Return all receipts for a purchase order."""
        ...

    async def create(self, data: GoodsReceiptCreate) -> GoodsReceiptResult:
        """Create a goods receipt with lines."""
        ...


class IProcurementInvoiceRepository(Protocol):
    """Protocol for procurement invoice repository."""

    async def get_by_id(self, id: str) -> ProcurementInvoiceResult | None:
        """Return procurement invoice by id or None."""
        ...

    async def list_by_purchase_order_id(
        self, purchase_order_id: str
    ) -> list[ProcurementInvoiceResult]:
        """Return all invoices for a purchase order."""
        ...

    async def create(self, data: ProcurementInvoiceCreate) -> ProcurementInvoiceResult:
        """Create a procurement invoice with lines."""
        ...

    async def update(
        self, id: str, data: ProcurementInvoiceUpdate
    ) -> ProcurementInvoiceResult | None:
        """Update invoice (status, paid_amount, notes); return result or None."""
        ...


class IProcurementPaymentRepository(Protocol):
    """Protocol for procurement payment repository."""

    async def list_by_invoice_id(
        self, procurement_invoice_id: str
    ) -> list[ProcurementPaymentResult]:
        """Return all payments for a procurement invoice."""
        ...

    async def create(self, data: ProcurementPaymentCreate) -> ProcurementPaymentResult:
        """Create a procurement payment."""
        ...


class IQuotationRepository(Protocol):
    """Protocol for quotation repository."""

    async def get_by_id(self, id: str) -> QuotationResult | None:
        """Return quotation by id or None."""
        ...

    async def list_by_purchase_request_id(self, purchase_request_id: str) -> list[QuotationResult]:
        """Return all quotations for a purchase request."""
        ...

    async def create(self, data: QuotationCreate) -> QuotationResult:
        """Create a quotation (PENDING)."""
        ...

    async def update_status(self, id: str, new_status: QuotationStatus) -> QuotationResult | None:
        """Update status; return updated result or None if not found."""
        ...

    async def count_accepted_by_purchase_request_id(self, purchase_request_id: str) -> int:
        """Return count of accepted quotations for a purchase request."""
        ...

    async def get_entity_by_id(self, id: str) -> QuotationEntity | None:
        """Return quotation as domain entity or None."""
        ...

    async def update_from_entity(self, entity: QuotationEntity) -> None:
        """Update persisted state from domain entity."""
        ...


class ILpoRepository(Protocol):
    """Protocol for LPO repository."""

    async def get_by_id(self, id: str) -> LpoResult | None:
        """Return LPO by id or None."""
        ...

    async def list(self) -> list[LpoResult]:
        """Return all LPOs."""
        ...

    async def create(
        self,
        lpo_number: str,
        quotation_id: str,
        purchase_request_id: str,
        supplier_id: str,
        amount_minor: int,
        currency: str,
    ) -> LpoResult:
        """Create an LPO (issued)."""
        ...

    async def get_entity_by_id(self, id: str) -> LpoEntity | None:
        """Return LPO as domain entity or None."""
        ...

    async def update_from_entity(self, entity: LpoEntity) -> None:
        """Update persisted state from domain entity."""
        ...


class IDeliveryNoteRepository(Protocol):
    """Protocol for delivery note repository."""

    async def get_by_id(self, id: str) -> DeliveryNoteResult | None:
        """Return delivery note by id or None."""
        ...

    async def list_by_lpo_id(self, lpo_id: str) -> list[DeliveryNoteResult]:
        """Return all delivery notes for an LPO."""
        ...

    async def create(self, data: DeliveryNoteCreate) -> DeliveryNoteResult:
        """Create a delivery note."""
        ...

    async def sum_amount_by_lpo_id(self, lpo_id: str) -> int:
        """Return total delivered amount (minor units) for an LPO."""
        ...


class IInvoiceRepository(Protocol):
    """Protocol for invoice repository."""

    async def get_by_id(self, id: str) -> InvoiceResult | None:
        """Return invoice by id or None."""
        ...

    async def list_by_lpo_id(self, lpo_id: str) -> list[InvoiceResult]:
        """Return all invoices for an LPO."""
        ...

    async def create(self, data: InvoiceCreate) -> InvoiceResult:
        """Create an invoice."""
        ...

    async def sum_amount_by_lpo_id(self, lpo_id: str) -> int:
        """Return total invoiced amount (minor units) for an LPO."""
        ...

    async def get_entity_by_id(self, id: str) -> InvoiceEntity | None:
        """Return invoice as domain entity or None."""
        ...

    async def update_from_entity(self, entity: InvoiceEntity) -> None:
        """Update persisted state from domain entity."""
        ...


class IPaymentRepository(Protocol):
    """Protocol for payment repository."""

    async def get_by_id(self, id: str) -> PaymentResult | None:
        """Return payment by id or None."""
        ...

    async def list_by_invoice_id(self, invoice_id: str) -> list[PaymentResult]:
        """Return all payments for an invoice."""
        ...

    async def create(self, data: PaymentCreate) -> PaymentResult:
        """Create a payment."""
        ...

    async def sum_amount_by_invoice_id(self, invoice_id: str) -> int:
        """Return total paid amount (minor units) for an invoice."""
        ...


class IBudgetRepository(Protocol):
    """Protocol for budget repository."""

    async def get_by_id(self, id: str) -> BudgetResult | None:
        """Return budget by id or None."""
        ...

    async def list(self) -> list[BudgetResult]:
        """Return all budgets."""
        ...

    async def create(self, data: BudgetCreate) -> BudgetResult:
        """Create a budget."""
        ...

    async def get_entity_by_id(self, id: str) -> BudgetEntity | None:
        """Return budget as domain entity or None."""
        ...

    async def update_from_entity(self, entity: BudgetEntity) -> None:
        """Update persisted state from domain entity."""
        ...


class IBudgetReservationRepository(Protocol):
    """Protocol for budget reservation repository."""

    async def get_by_id(self, id: str) -> BudgetReservationResult | None:
        """Return reservation by id or None."""
        ...

    async def list_by_budget_id(self, budget_id: str) -> list[BudgetReservationResult]:
        """Return all reservations for a budget."""
        ...

    async def create(self, data: BudgetReservationCreate) -> BudgetReservationResult:
        """Create a budget reservation."""
        ...

    async def sum_amount_by_budget_id(self, budget_id: str) -> int:
        """Return total reserved amount (minor units) for a budget."""
        ...


class IBudgetConsumptionRepository(Protocol):
    async def list_by_budget_id(
        self, budget_id: str
    ) -> list[BudgetConsumptionResult]:
        ...
    async def create(self, data: BudgetConsumptionCreate) -> BudgetConsumptionResult:
        ...


class ICostTrackingBreakdownRepository(Protocol):
    async def list_by_asset_id(
        self, asset_id: str
    ) -> list[CostTrackingBreakdownResult]:
        ...
    async def list_by_purchase_order_line_id(
        self, purchase_order_line_id: str
    ) -> list[CostTrackingBreakdownResult]:
        ...
    async def create(
        self, data: CostTrackingBreakdownCreate
    ) -> CostTrackingBreakdownResult:
        ...


class IClaimRepository(Protocol):
    """Protocol for claim repository."""

    async def get_by_id(self, id: str) -> ClaimResult | None:
        """Return claim by id or None."""
        ...

    async def list_by_lpo_id(self, lpo_id: str) -> list[ClaimResult]:
        """Return all claims for an LPO."""
        ...

    async def create(self, data: ClaimCreate) -> ClaimResult:
        """Create a claim."""
        ...

    async def get_entity_by_id(self, id: str) -> ClaimEntity | None:
        """Return claim as domain entity or None."""
        ...

    async def update_from_entity(self, entity: ClaimEntity) -> None:
        """Update persisted state from domain entity."""
        ...


class IAuditLogRepository(Protocol):
    """Protocol for audit log repository (append-only)."""

    async def append(
        self,
        entity_type: str,
        entity_id: str,
        action: str,
        actor: str,
        details: dict | None = None,
    ) -> AuditLogEntry:
        """Append an audit log entry. Returns the created entry."""
        ...

    async def list_by_entity(
        self,
        entity_type: str | None = None,
        entity_id: str | None = None,
        limit: int = 100,
    ) -> list[AuditLogEntry]:
        """List audit entries, optionally filtered by entity. Most recent first."""
        ...


class IBranchRepository(Protocol):
    """Protocol for branch repository."""

    async def get_by_id(self, id: str) -> BranchResult | None:
        ...

    async def list(self) -> list[BranchResult]:
        ...

    async def create(self, data: BranchCreate) -> BranchResult:
        ...

    async def update(self, id: str, data: BranchUpdate) -> BranchResult | None:
        ...


class ICostCenterRepository(Protocol):
    """Protocol for cost center repository."""

    async def get_by_id(self, id: str) -> CostCenterResult | None:
        ...

    async def list(self) -> list[CostCenterResult]:
        ...

    async def create(self, data: CostCenterCreate) -> CostCenterResult:
        ...

    async def update(self, id: str, data: CostCenterUpdate) -> CostCenterResult | None:
        ...


class IAssetCategoryRepository(Protocol):
    """Protocol for asset category repository."""

    async def get_by_id(self, id: str) -> AssetCategoryResult | None:
        ...

    async def list(self) -> list[AssetCategoryResult]:
        ...

    async def create(self, data: AssetCategoryCreate) -> AssetCategoryResult:
        ...

    async def update(
        self, id: str, data: AssetCategoryUpdate
    ) -> AssetCategoryResult | None:
        ...


class ICurrencyRepository(Protocol):
    """Protocol for currency repository (read-only reference)."""

    async def list(self) -> list[CurrencyResult]:
        ...

    async def get_by_code(self, code: str) -> CurrencyResult | None:
        ...


class ITagSchemeRepository(Protocol):
    """Protocol for tag scheme repository."""

    async def get_by_id(self, id: str) -> TagSchemeResult | None:
        ...

    async def list(self) -> list[TagSchemeResult]:
        ...

    async def create(self, data: TagSchemeCreate) -> TagSchemeResult:
        ...

    async def update(self, id: str, data: TagSchemeUpdate) -> TagSchemeResult | None:
        ...


class IAssetRepository(Protocol):
    """Protocol for asset repository."""

    async def get_by_id(self, id: str) -> AssetResult | None:
        ...

    async def list(self, include_soft_deleted: bool = False) -> list[AssetResult]:
        ...

    async def create(self, data: AssetCreate) -> AssetResult:
        ...

    async def update(self, id: str, data: AssetUpdate) -> AssetResult | None:
        ...

    async def list_status_history(self, asset_id: str) -> list[AssetStatusHistoryResult]:
        ...

    async def list_assignment_history(
        self, asset_id: str
    ) -> list[AssetAssignmentHistoryResult]:
        ...

    async def list_depreciation_schedule(
        self, asset_id: str
    ) -> list[AssetDepreciationScheduleResult]:
        ...

    async def list_valuation_history(
        self, asset_id: str
    ) -> list[AssetValuationHistoryResult]:
        ...

    async def create_depreciation_schedule(
        self, data: AssetDepreciationScheduleCreate
    ) -> AssetDepreciationScheduleResult:
        ...

    async def create_valuation_history(
        self, data: AssetValuationHistoryCreate
    ) -> AssetValuationHistoryResult:
        ...


class ISparePartRepository(Protocol):
    async def get_by_id(self, id: str) -> SparePartResult | None:
        ...
    async def list(self) -> list[SparePartResult]:
        ...
    async def create(self, data: SparePartCreate) -> SparePartResult:
        ...
    async def update(self, id: str, data: SparePartUpdate) -> SparePartResult | None:
        ...


class IFaultReportRepository(Protocol):
    async def get_by_id(self, id: str) -> FaultReportResult | None:
        ...
    async def list(self, asset_id: str | None = None) -> list[FaultReportResult]:
        ...
    async def create(self, data: FaultReportCreate) -> FaultReportResult:
        ...
    async def update(self, id: str, data: FaultReportUpdate) -> FaultReportResult | None:
        ...


class IRepairOrderRepository(Protocol):
    async def get_by_id(self, id: str) -> RepairOrderResult | None:
        ...
    async def list(self, asset_id: str | None = None) -> list[RepairOrderResult]:
        ...
    async def create(self, data: RepairOrderCreate) -> RepairOrderResult:
        ...
    async def update(self, id: str, data: RepairOrderUpdate) -> RepairOrderResult | None:
        ...
    async def list_status_history(
        self, repair_order_id: str
    ) -> list[RepairOrderStatusHistoryResult]:
        ...
    async def list_spare_part_usage(
        self, repair_order_id: str
    ) -> list[RepairSparePartUsageResult]:
        ...
    async def create_spare_part_usage(
        self, data: RepairSparePartUsageCreate
    ) -> RepairSparePartUsageResult:
        ...


class IWarrantyRepository(Protocol):
    async def get_by_id(self, id: str) -> WarrantyResult | None:
        ...
    async def list(self, asset_id: str | None = None) -> list[WarrantyResult]:
        ...
    async def create(self, data: WarrantyCreate) -> WarrantyResult:
        ...
    async def update(self, id: str, data: WarrantyUpdate) -> WarrantyResult | None:
        ...


class IVendorRepository(Protocol):
    """Protocol for vendor repository."""

    async def get_by_id(self, id: str) -> VendorResult | None:
        ...

    async def list(self) -> list[VendorResult]:
        ...

    async def create(self, data: VendorCreate) -> VendorResult:
        ...

    async def update(self, id: str, data: VendorUpdate) -> VendorResult | None:
        ...


class IInsurancePolicyRepository(Protocol):
    async def get_by_id(self, id: str) -> InsurancePolicyResult | None:
        ...
    async def list(
        self,
        insurer_vendor_id: str | None = None,
        status: str | None = None,
    ) -> list[InsurancePolicyResult]:
        ...
    async def create(self, data: InsurancePolicyCreate) -> InsurancePolicyResult:
        ...
    async def update(
        self, id: str, data: InsurancePolicyUpdate
    ) -> InsurancePolicyResult | None:
        ...
    async def list_assets(
        self, insurance_policy_id: str
    ) -> list[InsurancePolicyAssetResult]:
        ...
    async def create_asset(
        self, data: InsurancePolicyAssetCreate
    ) -> InsurancePolicyAssetResult:
        ...
    async def list_endorsements(
        self, insurance_policy_id: str
    ) -> list[InsuranceEndorsementResult]:
        ...
    async def create_endorsement(
        self, data: InsuranceEndorsementCreate
    ) -> InsuranceEndorsementResult:
        ...


class IInsuranceClaimRepository(Protocol):
    async def get_by_id(self, id: str) -> InsuranceClaimResult | None:
        ...
    async def list(
        self,
        insurance_policy_id: str | None = None,
        status: str | None = None,
    ) -> list[InsuranceClaimResult]:
        ...
    async def create(self, data: InsuranceClaimCreate) -> InsuranceClaimResult:
        ...
    async def update(
        self, id: str, data: InsuranceClaimUpdate
    ) -> InsuranceClaimResult | None:
        ...
    async def list_payouts(
        self, insurance_claim_id: str
    ) -> list[InsuranceClaimPayoutResult]:
        ...
    async def create_payout(
        self, data: InsuranceClaimPayoutCreate
    ) -> InsuranceClaimPayoutResult:
        ...


class IComplianceCheckRepository(Protocol):
    async def list(
        self,
        entity_type: str | None = None,
        entity_id: str | None = None,
    ) -> list[ComplianceCheckResult]:
        ...
    async def create(self, data: ComplianceCheckCreate) -> ComplianceCheckResult:
        ...


class IVendorContractRepository(Protocol):
    async def get_by_id(self, id: str) -> VendorContractResult | None:
        ...
    async def get_sla_by_id(self, id: str) -> VendorSLAResult | None:
        ...
    async def list(
        self,
        vendor_id: str | None = None,
        status: str | None = None,
    ) -> list[VendorContractResult]:
        ...
    async def create(self, data: VendorContractCreate) -> VendorContractResult:
        ...
    async def update(
        self, id: str, data: VendorContractUpdate
    ) -> VendorContractResult | None:
        ...
    async def list_slas(
        self, vendor_contract_id: str
    ) -> list[VendorSLAResult]:
        ...
    async def create_sla(
        self, data: VendorSLACreate
    ) -> VendorSLAResult:
        ...


class IVendorSLAInstanceRepository(Protocol):
    async def list_by_sla_id(
        self, vendor_sla_id: str
    ) -> list[VendorSLAInstanceResult]:
        ...
    async def create(
        self, data: VendorSLAInstanceCreate
    ) -> VendorSLAInstanceResult:
        ...


class IVendorPerformanceMetricRepository(Protocol):
    async def list_by_vendor_id(
        self, vendor_id: str
    ) -> list[VendorPerformanceMetricResult]:
        ...
    async def create(
        self, data: VendorPerformanceMetricCreate
    ) -> VendorPerformanceMetricResult:
        ...


class IUserRepository(Protocol):
    """Protocol for user repository (auth and identity)."""

    async def get_by_id(self, id: str) -> UserResult | None:
        """Return user by id or None."""
        ...

    async def get_by_email(self, email: str) -> UserLoginData | None:
        """Return user with login data by email or None (for password login)."""
        ...

    async def get_by_azure_oid(self, azure_oid: str) -> UserResult | None:
        """Return user by Azure object id or None."""
        ...

    async def create(
        self,
        email: str,
        password_hash: str | None = None,
        azure_oid: str | None = None,
        roles: list[str] | None = None,
    ) -> UserResult:
        """Create a user. Either password_hash or azure_oid must be set."""
        ...

    async def find_or_create_for_azure(self, azure_oid: str, email: str) -> UserResult:
        """Find user by azure_oid or create with email and azure_oid. Same transaction."""
        ...

    async def update_password(self, user_id: str, password_hash: str) -> None:
        """Update user password hash."""
        ...

    async def increment_failed_login(self, user_id: str) -> None:
        """Increment failed login count."""
        ...

    async def reset_failed_login(self, user_id: str) -> None:
        """Reset failed login count and clear locked_until."""
        ...

    async def set_locked_until(self, user_id: str, locked_until: datetime | None) -> None:
        """Set account locked_until timestamp (None to unlock)."""
        ...
