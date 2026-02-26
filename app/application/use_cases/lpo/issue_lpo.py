"""Issue LPO use case. Validates PR approved, quotation accepted, creates LPO."""

from app.application.dtos.lpo import LpoResult
from app.application.interfaces.lpo_number_generator import ILpoNumberGenerator
from app.application.interfaces.repositories import (
    ILpoRepository,
    IPurchaseRequestRepository,
    IQuotationRepository,
)
from app.domain.enums import PurchaseRequestStatus, QuotationStatus
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class IssueLpoUseCase:
    """Issues an LPO from an accepted quotation. PR must be APPROVED."""

    def __init__(
        self,
        lpo_repo: ILpoRepository,
        quotation_repo: IQuotationRepository,
        purchase_request_repo: IPurchaseRequestRepository,
        lpo_number_generator: ILpoNumberGenerator,
    ) -> None:
        self._lpo_repo = lpo_repo
        self._quotation_repo = quotation_repo
        self._purchase_request_repo = purchase_request_repo
        self._lpo_number_generator = lpo_number_generator

    async def execute(self, quotation_id: str) -> LpoResult:
        """Issue LPO for the given quotation. Validates PR approved and quotation accepted."""
        quotation = await self._quotation_repo.get_by_id(quotation_id)
        if quotation is None:
            raise ResourceNotFoundException("Quotation", quotation_id)
        if quotation.status != QuotationStatus.ACCEPTED:
            raise ValidationException(
                "Only an accepted quotation can be used to issue an LPO",
                field="quotation_id",
            )
        pr = await self._purchase_request_repo.get_by_id(quotation.purchase_request_id)
        if pr is None:
            raise ResourceNotFoundException("Purchase request", quotation.purchase_request_id)
        if pr.status != PurchaseRequestStatus.APPROVED:
            raise ValidationException(
                "Purchase request must be approved before issuing an LPO",
                field="quotation_id",
            )
        lpo_number = await self._lpo_number_generator.generate()
        return await self._lpo_repo.create(
            lpo_number=lpo_number,
            quotation_id=quotation_id,
            purchase_request_id=quotation.purchase_request_id,
            supplier_id=quotation.supplier_id,
            amount_minor=quotation.amount_minor,
            currency=quotation.currency,
        )
