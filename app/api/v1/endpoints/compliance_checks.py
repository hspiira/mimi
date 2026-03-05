"""Compliance check API."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_compliance_check_use_case,
    get_list_compliance_checks_use_case,
)
from app.application.dtos.compliance_check import (
    ComplianceCheckCreate as ComplianceCheckCreateDTO,
)
from app.application.use_cases.compliance_check import (
    CreateComplianceCheckUseCase,
    ListComplianceChecksUseCase,
)
from app.schemas.compliance_check import (
    ComplianceCheckCreate,
    ComplianceCheckResponse,
)

router = APIRouter()


def _to_response(dto) -> ComplianceCheckResponse:
    return ComplianceCheckResponse(
        id=dto.id,
        check_type=dto.check_type,
        check_name=dto.check_name,
        entity_type=dto.entity_type,
        entity_id=dto.entity_id,
        performed_at=dto.performed_at,
        result=dto.result,
        details=dto.details,
        created_by=dto.created_by,
        created_at=dto.created_at,
    )


@router.get("", response_model=list[ComplianceCheckResponse])
async def list_compliance_checks(
    use_case: Annotated[
        ListComplianceChecksUseCase, Depends(get_list_compliance_checks_use_case)
    ],
    entity_type: str | None = Query(None),
    entity_id: str | None = Query(None),
) -> list[ComplianceCheckResponse]:
    dtos = await use_case.execute(
        entity_type=entity_type,
        entity_id=entity_id,
    )
    return [_to_response(d) for d in dtos]


@router.post("", response_model=ComplianceCheckResponse, status_code=201)
async def create_compliance_check(
    body: ComplianceCheckCreate,
    use_case: Annotated[
        CreateComplianceCheckUseCase,
        Depends(get_create_compliance_check_use_case),
    ],
) -> ComplianceCheckResponse:
    dto = await use_case.execute(
        ComplianceCheckCreateDTO(
            check_type=body.check_type,
            check_name=body.check_name,
            entity_type=body.entity_type,
            entity_id=body.entity_id,
            result=body.result,
            details=body.details,
        )
    )
    return _to_response(dto)
