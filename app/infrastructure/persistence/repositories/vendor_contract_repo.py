"""Vendor contract and SLA repository implementation."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.vendor_contract import (
    VendorContractCreate,
    VendorContractResult,
    VendorContractUpdate,
    VendorSLACreate,
    VendorSLAResult,
)
from app.infrastructure.persistence.models.vendor_contract import VendorContract
from app.infrastructure.persistence.models.vendor_sla import VendorSLA


def _contract_to_result(c: VendorContract) -> VendorContractResult:
    return VendorContractResult(
        id=c.id,
        contract_number=c.contract_number,
        vendor_id=c.vendor_id,
        contract_type=c.contract_type,
        start_date=c.start_date,
        end_date=c.end_date,
        status=c.status,
        document_ref=c.document_ref,
        notes=c.notes,
        created_at=c.created_at,
        updated_at=c.updated_at,
    )


def _sla_to_result(s: VendorSLA) -> VendorSLAResult:
    return VendorSLAResult(
        id=s.id,
        vendor_contract_id=s.vendor_contract_id,
        sla_type=s.sla_type,
        target_minutes=s.target_minutes,
        severity_level=s.severity_level,
        created_at=s.created_at,
        updated_at=s.updated_at,
    )


class VendorContractRepository:
    """Implements IVendorContractRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> VendorContractResult | None:
        result = await self._session.execute(
            select(VendorContract).where(VendorContract.id == id)
        )
        row = result.scalar_one_or_none()
        return _contract_to_result(row) if row else None

    async def get_sla_by_id(self, id: str) -> VendorSLAResult | None:
        result = await self._session.execute(
            select(VendorSLA).where(VendorSLA.id == id)
        )
        row = result.scalar_one_or_none()
        return _sla_to_result(row) if row else None

    async def list(
        self,
        vendor_id: str | None = None,
        status: str | None = None,
    ) -> list[VendorContractResult]:
        q = select(VendorContract).order_by(
            VendorContract.start_date.desc()
        )
        if vendor_id is not None:
            q = q.where(VendorContract.vendor_id == vendor_id)
        if status is not None:
            q = q.where(VendorContract.status == status)
        result = await self._session.execute(q)
        return [_contract_to_result(c) for c in result.scalars().all()]

    async def create(
        self, data: VendorContractCreate
    ) -> VendorContractResult:
        c = VendorContract(
            contract_number=data.contract_number.strip(),
            vendor_id=data.vendor_id,
            contract_type=data.contract_type.strip(),
            start_date=data.start_date,
            end_date=data.end_date,
            status=data.status,
            document_ref=(
                data.document_ref.strip() if data.document_ref else None
            ),
            notes=data.notes.strip() if data.notes else None,
        )
        self._session.add(c)
        await self._session.flush()
        return _contract_to_result(c)

    async def update(
        self, id: str, data: VendorContractUpdate
    ) -> VendorContractResult | None:
        result = await self._session.execute(
            select(VendorContract).where(VendorContract.id == id)
        )
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.status is not None:
            row.status = data.status
        if data.document_ref is not None:
            row.document_ref = data.document_ref.strip() or None
        if data.notes is not None:
            row.notes = data.notes.strip() or None
        await self._session.flush()
        return _contract_to_result(row)

    async def list_slas(
        self, vendor_contract_id: str
    ) -> list[VendorSLAResult]:
        result = await self._session.execute(
            select(VendorSLA)
            .where(VendorSLA.vendor_contract_id == vendor_contract_id)
            .order_by(VendorSLA.sla_type)
        )
        return [_sla_to_result(s) for s in result.scalars().all()]

    async def create_sla(self, data: VendorSLACreate) -> VendorSLAResult:
        s = VendorSLA(
            vendor_contract_id=data.vendor_contract_id,
            sla_type=data.sla_type.strip(),
            target_minutes=data.target_minutes,
            severity_level=(
                data.severity_level.strip()
                if data.severity_level
                else None
            ),
        )
        self._session.add(s)
        await self._session.flush()
        return _sla_to_result(s)
