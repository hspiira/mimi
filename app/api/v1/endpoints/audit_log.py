"""Audit log API: read entries and optionally record events."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.v1.dependencies import (
    get_list_audit_log_use_case,
    get_record_audit_event_use_case,
)
from app.application.dtos.audit_log import AuditLogEntry
from app.application.use_cases.audit_log import ListAuditLogUseCase, RecordAuditEventUseCase
from app.schemas.audit_log import AuditLogEntryResponse, RecordAuditEventRequest

router = APIRouter()


def _to_response(entry: AuditLogEntry) -> AuditLogEntryResponse:
    return AuditLogEntryResponse(
        id=entry.id,
        entity_type=entry.entity_type,
        entity_id=entry.entity_id,
        action=entry.action,
        actor=entry.actor,
        created_at=entry.created_at,
        details=entry.details,
    )


@router.get("", response_model=list[AuditLogEntryResponse])
async def list_audit_log(
    use_case: Annotated[ListAuditLogUseCase, Depends(get_list_audit_log_use_case)],
    entity_type: str | None = None,
    entity_id: str | None = None,
    limit: int = 100,
) -> list[AuditLogEntryResponse]:
    """List audit log entries (optional filter by entity_type, entity_id). Most recent first."""
    dtos = await use_case.execute(
        entity_type=entity_type,
        entity_id=entity_id,
        limit=limit,
    )
    return [_to_response(e) for e in dtos]


@router.post("", response_model=AuditLogEntryResponse, status_code=201)
async def record_audit_event(
    body: RecordAuditEventRequest,
    use_case: Annotated[
        RecordAuditEventUseCase,
        Depends(get_record_audit_event_use_case),
    ],
) -> AuditLogEntryResponse:
    """Record an audit log entry (append-only)."""
    entry = await use_case.execute(
        entity_type=body.entity_type,
        entity_id=body.entity_id,
        action=body.action,
        actor=body.actor,
        details=body.details,
    )
    return _to_response(entry)
