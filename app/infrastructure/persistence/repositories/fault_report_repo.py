"""Fault report repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.fault_report import (
    FaultReportCreate,
    FaultReportResult,
    FaultReportUpdate,
)
from app.infrastructure.persistence.models.fault_report import FaultReport


def _to_result(f: FaultReport) -> FaultReportResult:
    return FaultReportResult(
        id=f.id,
        fault_number=f.fault_number,
        asset_id=f.asset_id,
        reported_at=f.reported_at,
        reported_by_user_id=f.reported_by_user_id,
        reported_by_contact=f.reported_by_contact,
        branch_id=f.branch_id,
        title=f.title,
        description=f.description,
        fault_type=f.fault_type,
        severity=f.severity,
        status=f.status,
        resolved_at=f.resolved_at,
        closed_at=f.closed_at,
        resolution_notes=f.resolution_notes,
        created_at=f.created_at,
        updated_at=f.updated_at,
    )


class FaultReportRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> FaultReportResult | None:
        r = await self._session.execute(select(FaultReport).where(FaultReport.id == id))
        row = r.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self, asset_id: str | None = None) -> list[FaultReportResult]:
        q = select(FaultReport).order_by(FaultReport.reported_at.desc())
        if asset_id is not None:
            q = q.where(FaultReport.asset_id == asset_id)
        r = await self._session.execute(q)
        return [_to_result(f) for f in r.scalars().all()]

    async def create(self, data: FaultReportCreate) -> FaultReportResult:
        kwargs: dict = {
            "fault_number": data.fault_number.strip(),
            "asset_id": data.asset_id,
            "title": data.title.strip(),
            "reported_by_user_id": data.reported_by_user_id,
            "reported_by_contact": data.reported_by_contact.strip() if data.reported_by_contact else None,
            "branch_id": data.branch_id,
            "description": data.description.strip() if data.description else None,
            "fault_type": data.fault_type,
            "severity": data.severity,
            "status": data.status,
            "resolution_notes": data.resolution_notes.strip() if data.resolution_notes else None,
            "created_by": data.created_by,
            "updated_by": data.updated_by,
        }
        if data.reported_at is not None:
            kwargs["reported_at"] = data.reported_at
        f = FaultReport(**kwargs)
        self._session.add(f)
        await self._session.flush()
        return _to_result(f)

    async def update(self, id: str, data: FaultReportUpdate) -> FaultReportResult | None:
        r = await self._session.execute(select(FaultReport).where(FaultReport.id == id))
        row = r.scalar_one_or_none()
        if row is None:
            return None
        if data.title is not None:
            row.title = data.title.strip()
        if data.description is not None:
            row.description = data.description.strip() or None
        if data.fault_type is not None:
            row.fault_type = data.fault_type
        if data.severity is not None:
            row.severity = data.severity
        if data.status is not None:
            row.status = data.status
        if data.resolved_at is not None:
            row.resolved_at = data.resolved_at
        if data.closed_at is not None:
            row.closed_at = data.closed_at
        if data.resolution_notes is not None:
            row.resolution_notes = data.resolution_notes.strip() or None
        if data.updated_by is not None:
            row.updated_by = data.updated_by
        await self._session.flush()
        return _to_result(row)
