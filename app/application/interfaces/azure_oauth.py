"""Azure OAuth client interface (port)."""

from typing import Protocol

from app.application.dtos.azure import AzureUserInfo


class IAzureOAuthClient(Protocol):
    """Protocol for Azure AD OAuth2 (authorization code flow)."""

    def get_authorize_url(self, state: str) -> str:
        """Return the Azure authorize URL with the given state."""
        ...

    async def exchange_code_for_id_token(self, code: str) -> AzureUserInfo:
        """Exchange authorization code for tokens; validate id_token; return user info."""
        ...

    def validate_state(self, state: str) -> bool:
        """Return True if state is valid and consume it (one-time use)."""
        ...

    def create_state(self) -> str:
        """Generate and store a new state; return the state string."""
        ...
