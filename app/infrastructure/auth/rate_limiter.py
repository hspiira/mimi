"""Simple in-memory rate limiter for auth endpoints (e.g. login by IP)."""

import time
from collections import defaultdict

# IP -> list of request timestamps (pruned to window)
_login_attempts: dict[str, list[float]] = defaultdict(list)
_WINDOW_SECONDS = 60
_MAX_REQUESTS = 10


def check_login_rate_limit(client_host: str) -> None:
    """Raise no exception if under limit; otherwise raise RuntimeError (caller maps to 429)."""
    now = time.monotonic()
    key = client_host or "unknown"
    attempts = _login_attempts[key]
    # Drop timestamps outside window
    attempts[:] = [t for t in attempts if now - t < _WINDOW_SECONDS]
    if len(attempts) >= _MAX_REQUESTS:
        raise RuntimeError("Too many login attempts")
    attempts.append(now)
