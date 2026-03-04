"""Azure AD OAuth2 client: authorize URL, state, token exchange, id_token validation."""

import secrets
import time
from urllib.parse import urlencode

import httpx
import jwt
from jwt import PyJWKClient

from app.application.dtos.azure import AzureUserInfo
from app.core.config import Settings

# In-memory state store: state -> expiry timestamp. For multi-instance use Redis/DB.
_pending_states: dict[str, float] = {}
_STATE_TTL_SECONDS = 600


class AzureOAuthClient:
    """Implements IAzureOAuthClient for Azure AD / Entra ID."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._tenant = settings.azure_tenant_id
        self._client_id = settings.azure_client_id
        self._client_secret = settings.azure_client_secret
        self._redirect_uri = settings.azure_redirect_uri
        self._base = f"https://login.microsoftonline.com/{self._tenant}"
        self._jwks_url = f"{self._base}/discovery/v2.0/keys"

    def get_authorize_url(self, state: str) -> str:
        """Return the Azure authorize URL with the given state."""
        params = {
            "client_id": self._client_id,
            "response_type": "code",
            "redirect_uri": self._redirect_uri,
            "response_mode": "query",
            "scope": "openid email profile",
            "state": state,
        }
        return f"{self._base}/oauth2/v2.0/authorize?{urlencode(params)}"

    def create_state(self) -> str:
        """Generate and store a new state; return the state string."""
        state = secrets.token_urlsafe(32)
        _pending_states[state] = time.time() + _STATE_TTL_SECONDS
        return state

    def validate_state(self, state: str) -> bool:
        """Return True if state is valid and consume it (one-time use)."""
        if not state:
            return False
        expiry = _pending_states.pop(state, None)
        if expiry is None:
            return False
        if time.time() > expiry:
            return False
        return True

    async def exchange_code_for_id_token(self, code: str) -> AzureUserInfo:
        """Exchange authorization code for tokens; validate id_token; return user info."""
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{self._base}/oauth2/v2.0/token",
                data={
                    "client_id": self._client_id,
                    "client_secret": self._client_secret,
                    "code": code,
                    "redirect_uri": self._redirect_uri,
                    "grant_type": "authorization_code",
                },
                headers={"Content-Type": "application/x-www-form-urlencoded"},
            )
            resp.raise_for_status()
            data = resp.json()
        id_token = data.get("id_token")
        if not id_token:
            raise ValueError("No id_token in response")

        jwks_client = PyJWKClient(self._jwks_url)
        signing_key = jwks_client.get_signing_key_from_jwt(id_token)
        payload = jwt.decode(
            id_token,
            signing_key.key,
            algorithms=["RS256"],
            audience=self._client_id,
            issuer=f"{self._base}/v2.0",
        )
        oid = payload.get("oid") or payload.get("sub")
        email = payload.get("email") or payload.get("preferred_username") or ""
        if not oid:
            raise ValueError("No oid in id_token")
        return AzureUserInfo(oid=oid, email=email)
