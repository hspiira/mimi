"""DTOs for Azure OAuth (SSO)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AzureUserInfo:
    """Identity from Azure id_token (oid and email)."""

    oid: str
    email: str
