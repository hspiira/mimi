"""Compliance check repository implementation."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.compliance_check import (
    ComplianceCheckCreate,
    ComplianceCheckResult,
)
from app.infrastructure.persistence.models.compliance_check import ComplianceCheck


def _to_result(c: ComplianceCheck) -> ComplianceCheckResult:
    return ComplianceCheckResult(
        id=c.id,
        check_type=c.check_type,
        check_name=c.check_name,
        entity_type=c.entity_type,
        entity_id=c.entity_id,
        performed_at=c.performed_at,
        result=c.result,
        details=c.details,
        created_by=c.created_by,
        created_at=c.created_at,
    )


class ComplianceCheckRepository:
    """Implements IComplianceCheckRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list(
        self,
        entity_type: str | None = None,
        entity_id: str | None = None,
    ) -> list[ComplianceCheckResult]:
        q = select(ComplianceCheck).order_by(
            ComplianceCheck.performed_at.desc()
        )
        if entity_type is not None:
            q = q.where(ComplianceCheck.entity_type == entity_type)
        if entity_id is not None:
            q = q.where(ComplianceCheck.entity_id == entity_id)
        result = await self._session.execute(q)
        return [_to_result(r) for r in result.scalars().all()]

    async def create(
        self, data: ComplianceCheckCreate
    ) -> ComplianceCheckResult:
        c = ComplianceCheck(
            check_type=data.check_type.strip(),
            check_name=data.check_name.strip(),
            entity_type=data.entity_type.strip() if data.entity_type else None,
            entity_id=data.entity_id,
            result=data.result,
            details=data.details,
            created_by=data.created_by,
        )
        self._session.add(c)
        await self._session.flush()
        return _to_result(c)
