"""Fault report API."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_fault_report_use_case,
    get_fault_report_repository,
    get_list_fault_reports_use_case,
    get_update_fault_report_use_case,
)
from app.application.dtos.fault_report import (
    FaultReportCreate as FaultReportCreateDTO,
    FaultReportUpdate as FaultReportUpdateDTO,
)
from app.application.use_cases.fault_report import (
    CreateFaultReportUseCase,
    ListFaultReportsUseCase,
    UpdateFaultReportUseCase,
)
from app.domain.exceptions import ResourceNotFoundException
from app.infrastructure.persistence.repositories.fault_report_repo import (
    FaultReportRepository,
)
from app.schemas.fault_report import (
    FaultReportCreate,
    FaultReportResponse,
    FaultReportUpdate,
)

router = APIRouter()


def _to_response(dto):
    return FaultReportResponse(
        id=dto.id,
        fault_number=dto.fault_number,
        asset_id=dto.asset_id,
        reported_at=dto.reported_at,
        reported_by_user_id=dto.reported_by_user_id,
        reported_by_contact=dto.reported_by_contact,
        branch_id=dto.branch_id,
        title=dto.title,
        description=dto.description,
        fault_type=dto.fault_type,
        severity=dto.severity,
        status=dto.status,
        resolved_at=dto.resolved_at,
        closed_at=dto.closed_at,
        resolution_notes=dto.resolution_notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


@router.get("", response_model=list[FaultReportResponse])
async def list_fault_reports(
    use_case: Annotated[ListFaultReportsUseCase, Depends(get_list_fault_reports_use_case)],
    asset_id: str | None = Query(None),
):
    dtos = await use_case.execute(asset_id=asset_id)
    return [_to_response(d) for d in dtos]


@router.post("", response_model=FaultReportResponse, status_code=201)
async def create_fault_report(
    body: FaultReportCreate,
    use_case: Annotated[CreateFaultReportUseCase, Depends(get_create_fault_report_use_case)],
):
    dto = await use_case.execute(
        FaultReportCreateDTO(
            fault_number=body.fault_number,
            asset_id=body.asset_id,
            title=body.title,
            reported_at=body.reported_at,
            reported_by_user_id=body.reported_by_user_id,
            reported_by_contact=body.reported_by_contact,
            branch_id=body.branch_id,
            description=body.description,
            fault_type=body.fault_type,
            severity=body.severity,
            status=body.status,
            resolution_notes=body.resolution_notes,
        )
    )
    return _to_response(dto)


@router.get("/{fault_report_id}", response_model=FaultReportResponse)
async def get_fault_report(
    fault_report_id: str,
    repo: Annotated[FaultReportRepository, Depends(get_fault_report_repository)],
):
    dto = await repo.get_by_id(fault_report_id)
    if dto is None:
        raise ResourceNotFoundException("fault_report", fault_report_id)
    return _to_response(dto)


@router.patch("/{fault_report_id}", response_model=FaultReportResponse)
async def update_fault_report(
    fault_report_id: str,
    body: FaultReportUpdate,
    use_case: Annotated[UpdateFaultReportUseCase, Depends(get_update_fault_report_use_case)],
):
    dto = await use_case.execute(
        fault_report_id,
        FaultReportUpdateDTO(
            title=body.title,
            description=body.description,
            fault_type=body.fault_type,
            severity=body.severity,
            status=body.status,
            resolved_at=body.resolved_at,
            closed_at=body.closed_at,
            resolution_notes=body.resolution_notes,
        ),
    )
    if dto is None:
        raise ResourceNotFoundException("fault_report", fault_report_id)
    return _to_response(dto)
