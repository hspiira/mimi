"""Approval repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.purchase_request import ApprovalCreate, ApprovalResult
from app.infrastructure.persistence.models.approval import Approval as ApprovalModel


def _to_result(m: ApprovalModel) -> ApprovalResult:
    return ApprovalResult(
        id=m.id,
        approvable_type=m.approvable_type,
        approvable_id=m.approvable_id,
        approval_level=m.approval_level,
        status=m.status,
        approver_user_id=m.approver_user_id,
        due_at=m.due_at,
        decided_at=m.decided_at,
        decision_notes=m.decision_notes,
        created_at=m.created_at,
        updated_at=m.updated_at,
    )


class ApprovalRepository:
    """Implements IApprovalRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_by_approvable(
        self, approvable_type: str, approvable_id: str
    ) -> list[ApprovalResult]:
        result = await self._session.execute(
            select(ApprovalModel)
            .where(ApprovalModel.approvable_type == approvable_type)
            .where(ApprovalModel.approvable_id == approvable_id)
            .order_by(ApprovalModel.approval_level)
        )
        rows = result.scalars().all()
        return [_to_result(r) for r in rows]

    async def create(self, data: ApprovalCreate) -> ApprovalResult:
        m = ApprovalModel(
            approvable_type=data.approvable_type,
            approvable_id=data.approvable_id,
            approval_level=data.approval_level,
            status=data.status,
            approver_user_id=data.approver_user_id,
            due_at=data.due_at,
            decision_notes=data.decision_notes,
        )
        self._session.add(m)
        await self._session.flush()
        return _to_result(m)
