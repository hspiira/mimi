"""ORM models. Import all so Alembic can see metadata."""

from app.infrastructure.persistence.models.asset import Asset
from app.infrastructure.persistence.models.asset_depreciation_schedule import (
    AssetDepreciationSchedule,
)
from app.infrastructure.persistence.models.asset_assignment_history import (
    AssetAssignmentHistory,
)
from app.infrastructure.persistence.models.asset_category import AssetCategory
from app.infrastructure.persistence.models.asset_status_history import (
    AssetStatusHistory,
)
from app.infrastructure.persistence.models.asset_valuation_history import (
    AssetValuationHistory,
)
from app.infrastructure.persistence.models.audit_log import AuditLog
from app.infrastructure.persistence.models.fault_report import FaultReport
from app.infrastructure.persistence.models.branch import Branch
from app.infrastructure.persistence.models.budget import Budget, BudgetReservation
from app.infrastructure.persistence.models.budget_consumption import (
    BudgetConsumption,
)
from app.infrastructure.persistence.models.cost_tracking_breakdown import (
    CostTrackingBreakdown,
)
from app.infrastructure.persistence.models.claim import Claim
from app.infrastructure.persistence.models.compliance_check import ComplianceCheck
from app.infrastructure.persistence.models.cost_center import CostCenter
from app.infrastructure.persistence.models.currency import Currency
from app.infrastructure.persistence.models.delivery_note import DeliveryNote
from app.infrastructure.persistence.models.insurance_claim import InsuranceClaim
from app.infrastructure.persistence.models.insurance_claim_payout import (
    InsuranceClaimPayout,
)
from app.infrastructure.persistence.models.insurance_endorsement import (
    InsuranceEndorsement,
)
from app.infrastructure.persistence.models.insurance_policy import InsurancePolicy
from app.infrastructure.persistence.models.insurance_policy_asset import (
    InsurancePolicyAsset,
)
from app.infrastructure.persistence.models.goods_receipt import GoodsReceipt
from app.infrastructure.persistence.models.goods_receipt_line import (
    GoodsReceiptLine,
)
from app.infrastructure.persistence.models.domain_event import DomainEventRecord
from app.infrastructure.persistence.models.invoice import Invoice
from app.infrastructure.persistence.models.lpo import Lpo, LpoSequence
from app.infrastructure.persistence.models.payment import Payment
from app.infrastructure.persistence.models.approval import Approval
from app.infrastructure.persistence.models.purchase_request import PurchaseRequest
from app.infrastructure.persistence.models.purchase_request_line import (
    PurchaseRequestLine,
)
from app.infrastructure.persistence.models.purchase_order import PurchaseOrder
from app.infrastructure.persistence.models.purchase_order_line import (
    PurchaseOrderLine,
)
from app.infrastructure.persistence.models.procurement_invoice import (
    ProcurementInvoice,
)
from app.infrastructure.persistence.models.procurement_invoice_line import (
    ProcurementInvoiceLine,
)
from app.infrastructure.persistence.models.procurement_payment import (
    ProcurementPayment,
)
from app.infrastructure.persistence.models.quotation import Quotation
from app.infrastructure.persistence.models.repair_order import RepairOrder
from app.infrastructure.persistence.models.repair_order_status_history import (
    RepairOrderStatusHistory,
)
from app.infrastructure.persistence.models.repair_spare_part_usage import (
    RepairSparePartUsage,
)
from app.infrastructure.persistence.models.session import Session
from app.infrastructure.persistence.models.spare_part import SparePart
from app.infrastructure.persistence.models.spare_part_movement import (
    SparePartMovement,
)
from app.infrastructure.persistence.models.supplier import Supplier
from app.infrastructure.persistence.models.tag_scheme import TagScheme
from app.infrastructure.persistence.models.user import User
from app.infrastructure.persistence.models.vendor import Vendor
from app.infrastructure.persistence.models.vendor_contract import VendorContract
from app.infrastructure.persistence.models.vendor_performance_metric import (
    VendorPerformanceMetric,
)
from app.infrastructure.persistence.models.vendor_sla import VendorSLA
from app.infrastructure.persistence.models.vendor_sla_instance import (
    VendorSLAInstance,
)
from app.infrastructure.persistence.models.warranty import Warranty

__all__ = [
    "Asset",
    "AssetAssignmentHistory",
    "AssetCategory",
    "AssetDepreciationSchedule",
    "AssetStatusHistory",
    "AssetValuationHistory",
    "AuditLog",
    "Branch",
    "FaultReport",
    "Budget",
    "BudgetConsumption",
    "BudgetReservation",
    "CostTrackingBreakdown",
    "Claim",
    "ComplianceCheck",
    "CostCenter",
    "Currency",
    "DeliveryNote",
    "GoodsReceipt",
    "GoodsReceiptLine",
    "InsuranceClaim",
    "InsuranceClaimPayout",
    "InsuranceEndorsement",
    "InsurancePolicy",
    "InsurancePolicyAsset",
    "DomainEventRecord",
    "Invoice",
    "Lpo",
    "LpoSequence",
    "Approval",
    "Payment",
    "PurchaseRequest",
    "PurchaseRequestLine",
    "PurchaseOrder",
    "PurchaseOrderLine",
    "ProcurementInvoice",
    "ProcurementInvoiceLine",
    "ProcurementPayment",
    "Quotation",
    "RepairOrder",
    "RepairOrderStatusHistory",
    "RepairSparePartUsage",
    "Session",
    "SparePart",
    "SparePartMovement",
    "Supplier",
    "TagScheme",
    "User",
    "Vendor",
    "VendorContract",
    "VendorPerformanceMetric",
    "VendorSLA",
    "VendorSLAInstance",
    "Warranty",
]
