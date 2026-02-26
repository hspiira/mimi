"""Update purchase request status use case. Validates allowed transitions."""

from app.application.dtos.purchase_request import PurchaseRequestResult
from app.application.interfaces.repositories import (
    IPurchaseRequestRepository,
    IQuotationRepository,
)
from app.domain.enums import PurchaseRequestStatus, PURCHASE_REQUEST_TRANSITIONS
from app.domain.exceptions import TransitionViolationException, ValidationException


class UpdatePurchaseRequestStatusUseCase:
    """Updates purchase request status with transition validation."""

    def __init__(
        self,
        repo: IPurchaseRequestRepository,
        quotation_repo: IQuotationRepository | None = None,
    ) -> None:
        self._repo = repo
        self._quotation_repo = quotation_repo

    async def execute(
        self,
        id: str,
        new_status: PurchaseRequestStatus,
    ) -> PurchaseRequestResult | None:
        """Update status if transition is allowed. Return result or None if not found."""
        current = await self._repo.get_by_id(id)
        if current is None:
            return None
        allowed = PURCHASE_REQUEST_TRANSITIONS.get(current.status, set())
        if new_status not in allowed:
            raise TransitionViolationException(
                f"Transition from {current.status.value} to {new_status.value} is not allowed",
                from_status=current.status.value,
                to_status=new_status.value,
            )
        if new_status == PurchaseRequestStatus.APPROVED and self._quotation_repo is not None:
            accepted_count = await self._quotation_repo.count_accepted_by_purchase_request_id(id)
            if accepted_count < 1:
                raise ValidationException(
                    "Purchase request cannot be approved without at least one accepted quotation",
                    field="status",
                )
        return await self._repo.update_status(id, new_status)
