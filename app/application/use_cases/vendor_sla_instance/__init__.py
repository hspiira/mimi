"""Vendor SLA instance use cases."""

from app.application.use_cases.vendor_sla_instance.create_sla_instance import (
    CreateVendorSLAInstanceUseCase,
)
from app.application.use_cases.vendor_sla_instance.list_sla_instances import (
    ListVendorSLAInstancesUseCase,
)

__all__ = [
    "CreateVendorSLAInstanceUseCase",
    "ListVendorSLAInstancesUseCase",
]
