"""UTC datetime utilities for consistent timezone handling.

All datetime values in the system should be timezone-aware UTC.
Use these helpers instead of datetime.now() or datetime.utcnow().

Single place for: current time, parsing, serialization, and normalization to UTC.
"""

from datetime import UTC, datetime


def utc_now() -> datetime:
    """Return the current UTC datetime with timezone info.

    Use this instead of:
        - datetime.now() — naive, uses local timezone
        - datetime.utcnow() — naive, deprecated in Python 3.12
        - datetime.now(UTC) — correct but verbose

    Returns:
        Timezone-aware datetime in UTC.
    """
    return datetime.now(UTC)


def ensure_utc(dt: datetime | None) -> datetime | None:
    """Ensure a datetime is UTC-aware.

    If None, returns None. If naive, assumes UTC and attaches timezone.
    If aware, converts to UTC. Use at repository/persistence boundaries.

    Args:
        dt: A datetime that may be naive or aware.

    Returns:
        UTC-aware datetime or None.
    """
    if dt is None:
        return None
    if dt.tzinfo is None:
        return dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


def from_timestamp_utc(timestamp: float) -> datetime:
    """Create a UTC-aware datetime from a Unix timestamp.

    Args:
        timestamp: Unix timestamp (seconds since epoch).

    Returns:
        UTC-aware datetime.
    """
    return datetime.fromtimestamp(timestamp, tz=UTC)


def from_timestamp_ms_utc(timestamp_ms: int) -> datetime:
    """Create a UTC-aware datetime from a millisecond Unix timestamp.

    Args:
        timestamp_ms: Unix timestamp in milliseconds.

    Returns:
        UTC-aware datetime.
    """
    return datetime.fromtimestamp(timestamp_ms / 1000, tz=UTC)


def parse_iso_utc(s: str) -> datetime:
    """Parse an ISO 8601 string and return UTC-aware datetime.

    Accepts:
        - "Z" or "+00:00" suffix (aware UTC)
        - Other offsets (converted to UTC)
        - No offset (naive) — assumed to be UTC

    Args:
        s: ISO 8601 datetime string (e.g. from API or DB).

    Returns:
        UTC-aware datetime.

    Raises:
        ValueError: If the string cannot be parsed.
    """
    normalized = s.strip().replace("Z", "+00:00")
    dt = datetime.fromisoformat(normalized)
    return ensure_utc(dt) if dt.tzinfo is None else dt.astimezone(UTC)


def to_iso_utc(dt: datetime) -> str:
    """Serialize a datetime to ISO 8601 in UTC.

    Use for API responses and consistent storage. Uses Z suffix for UTC.

    Args:
        dt: Any datetime (naive or aware); converted to UTC.

    Returns:
        ISO 8601 string with Z (e.g. "2026-03-04T12:00:00Z").
    """
    u = dt.astimezone(UTC) if dt.tzinfo is not None else dt.replace(tzinfo=UTC)
    return u.isoformat().replace("+00:00", "Z")


__all__ = [
    "UTC",
    "ensure_utc",
    "from_timestamp_ms_utc",
    "from_timestamp_utc",
    "parse_iso_utc",
    "to_iso_utc",
    "utc_now",
]
