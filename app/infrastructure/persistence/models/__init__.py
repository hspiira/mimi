"""ORM models. Import all so Alembic can see metadata."""

from app.infrastructure.persistence.models.asset import Asset
from app.infrastructure.persistence.models.asset_assignment_history import (
    AssetAssignmentHistory,
)
from app.infrastructure.persistence.models.asset_category import AssetCategory
from app.infrastructure.persistence.models.asset_status_history import (
    AssetStatusHistory,
)
from app.infrastructure.persistence.models.audit_log import AuditLog
from app.infrastructure.persistence.models.branch import Branch
from app.infrastructure.persistence.models.budget import Budget, BudgetReservation
from app.infrastructure.persistence.models.claim import Claim
from app.infrastructure.persistence.models.cost_center import CostCenter
from app.infrastructure.persistence.models.currency import Currency
from app.infrastructure.persistence.models.delivery_note import DeliveryNote
from app.infrastructure.persistence.models.domain_event import DomainEventRecord
from app.infrastructure.persistence.models.invoice import Invoice
from app.infrastructure.persistence.models.lpo import Lpo, LpoSequence
from app.infrastructure.persistence.models.payment import Payment
from app.infrastructure.persistence.models.purchase_request import PurchaseRequest
from app.infrastructure.persistence.models.quotation import Quotation
from app.infrastructure.persistence.models.session import Session
from app.infrastructure.persistence.models.supplier import Supplier
from app.infrastructure.persistence.models.tag_scheme import TagScheme
from app.infrastructure.persistence.models.user import User

__all__ = [
    "Asset",
    "AssetAssignmentHistory",
    "AssetCategory",
    "AssetStatusHistory",
    "AuditLog",
    "Branch",
    "Budget",
    "BudgetReservation",
    "Claim",
    "CostCenter",
    "Currency",
    "DeliveryNote",
    "DomainEventRecord",
    "Invoice",
    "Lpo",
    "LpoSequence",
    "Payment",
    "PurchaseRequest",
    "Quotation",
    "Session",
    "Supplier",
    "TagScheme",
    "User",
]
