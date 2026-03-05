"""Vendor contract and SLA API."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.v1.dependencies import (
    get_create_vendor_contract_sla_use_case,
    get_create_vendor_contract_use_case,
    get_create_vendor_sla_instance_use_case,
    get_get_vendor_contract_use_case,
    get_list_vendor_contract_slas_use_case,
    get_list_vendor_contracts_use_case,
    get_list_vendor_sla_instances_use_case,
    get_update_vendor_contract_use_case,
)
from app.application.dtos.vendor_contract import (
    VendorContractCreate as VendorContractCreateDTO,
    VendorContractUpdate as VendorContractUpdateDTO,
    VendorSLACreate as VendorSLACreateDTO,
    VendorSLAInstanceCreate as VendorSLAInstanceCreateDTO,
)
from app.application.use_cases.vendor_contract import (
    CreateVendorContractSLAUseCase,
    CreateVendorContractUseCase,
    GetVendorContractUseCase,
    ListVendorContractSLAsUseCase,
    ListVendorContractsUseCase,
    UpdateVendorContractUseCase,
)
from app.application.use_cases.vendor_sla_instance import (
    CreateVendorSLAInstanceUseCase,
    ListVendorSLAInstancesUseCase,
)
from app.schemas.vendor_contract import (
    VendorContractCreate,
    VendorContractResponse,
    VendorContractUpdate,
    VendorSLACreate,
    VendorSLAResponse,
    VendorSLAInstanceCreate,
    VendorSLAInstanceResponse,
)

router = APIRouter()


def _contract_to_response(dto) -> VendorContractResponse:
    return VendorContractResponse(
        id=dto.id,
        contract_number=dto.contract_number,
        vendor_id=dto.vendor_id,
        contract_type=dto.contract_type,
        start_date=dto.start_date,
        end_date=dto.end_date,
        status=dto.status,
        document_ref=dto.document_ref,
        notes=dto.notes,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def _sla_to_response(dto) -> VendorSLAResponse:
    return VendorSLAResponse(
        id=dto.id,
        vendor_contract_id=dto.vendor_contract_id,
        sla_type=dto.sla_type,
        target_minutes=dto.target_minutes,
        severity_level=dto.severity_level,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def _sla_instance_to_response(dto) -> VendorSLAInstanceResponse:
    return VendorSLAInstanceResponse(
        id=dto.id,
        vendor_sla_id=dto.vendor_sla_id,
        repair_order_id=dto.repair_order_id,
        started_at=dto.started_at,
        due_at=dto.due_at,
        completed_at=dto.completed_at,
        status=dto.status,
        created_at=dto.created_at,
    )


@router.get("", response_model=list[VendorContractResponse])
async def list_vendor_contracts(
    use_case: Annotated[
        ListVendorContractsUseCase, Depends(get_list_vendor_contracts_use_case)
    ],
    vendor_id: str | None = Query(None),
    status: str | None = Query(None),
) -> list[VendorContractResponse]:
    dtos = await use_case.execute(
        vendor_id=vendor_id,
        status=status,
    )
    return [_contract_to_response(d) for d in dtos]


@router.post("", response_model=VendorContractResponse, status_code=201)
async def create_vendor_contract(
    body: VendorContractCreate,
    use_case: Annotated[
        CreateVendorContractUseCase, Depends(get_create_vendor_contract_use_case)
    ],
) -> VendorContractResponse:
    dto = await use_case.execute(
        VendorContractCreateDTO(
            contract_number=body.contract_number,
            vendor_id=body.vendor_id,
            contract_type=body.contract_type,
            start_date=body.start_date,
            end_date=body.end_date,
            status=body.status,
            document_ref=body.document_ref,
            notes=body.notes,
        )
    )
    return _contract_to_response(dto)


@router.get("/{contract_id}", response_model=VendorContractResponse)
async def get_vendor_contract(
    contract_id: str,
    use_case: Annotated[
        GetVendorContractUseCase, Depends(get_get_vendor_contract_use_case)
    ],
) -> VendorContractResponse:
    dto = await use_case.execute(contract_id)
    return _contract_to_response(dto)


@router.patch("/{contract_id}", response_model=VendorContractResponse)
async def update_vendor_contract(
    contract_id: str,
    body: VendorContractUpdate,
    use_case: Annotated[
        UpdateVendorContractUseCase, Depends(get_update_vendor_contract_use_case)
    ],
) -> VendorContractResponse:
    dto = await use_case.execute(
        contract_id,
        VendorContractUpdateDTO(
            status=body.status,
            document_ref=body.document_ref,
            notes=body.notes,
        ),
    )
    return _contract_to_response(dto)


@router.get(
    "/{contract_id}/slas",
    response_model=list[VendorSLAResponse],
)
async def list_vendor_contract_slas(
    contract_id: str,
    use_case: Annotated[
        ListVendorContractSLAsUseCase,
        Depends(get_list_vendor_contract_slas_use_case),
    ],
) -> list[VendorSLAResponse]:
    dtos = await use_case.execute(contract_id)
    return [_sla_to_response(d) for d in dtos]


@router.post(
    "/{contract_id}/slas",
    response_model=VendorSLAResponse,
    status_code=201,
)
async def create_vendor_contract_sla(
    contract_id: str,
    body: VendorSLACreate,
    use_case: Annotated[
        CreateVendorContractSLAUseCase,
        Depends(get_create_vendor_contract_sla_use_case),
    ],
) -> VendorSLAResponse:
    dto = await use_case.execute(
        VendorSLACreateDTO(
            vendor_contract_id=contract_id,
            sla_type=body.sla_type,
            target_minutes=body.target_minutes,
            severity_level=body.severity_level,
        )
    )
    return _sla_to_response(dto)


@router.get(
    "/{contract_id}/slas/{sla_id}/instances",
    response_model=list[VendorSLAInstanceResponse],
)
async def list_vendor_sla_instances(
    contract_id: str,
    sla_id: str,
    use_case: Annotated[
        ListVendorSLAInstancesUseCase,
        Depends(get_list_vendor_sla_instances_use_case),
    ],
) -> list[VendorSLAInstanceResponse]:
    dtos = await use_case.execute(sla_id)
    return [_sla_instance_to_response(d) for d in dtos]


@router.post(
    "/{contract_id}/slas/{sla_id}/instances",
    response_model=VendorSLAInstanceResponse,
    status_code=201,
)
async def create_vendor_sla_instance(
    contract_id: str,
    sla_id: str,
    body: VendorSLAInstanceCreate,
    use_case: Annotated[
        CreateVendorSLAInstanceUseCase,
        Depends(get_create_vendor_sla_instance_use_case),
    ],
) -> VendorSLAInstanceResponse:
    dto = await use_case.execute(
        VendorSLAInstanceCreateDTO(
            vendor_sla_id=sla_id,
            repair_order_id=body.repair_order_id,
            due_at=body.due_at,
            status=body.status,
        )
    )
    return _sla_instance_to_response(dto)
