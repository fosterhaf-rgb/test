from datetime import datetime, timezone
from store import SessionStore, remaining_ttl


def authenticate(store: SessionStore, headers: dict[str, str]) -> str | None:
    session_id = headers.get("X-Session-ID")
    if not session_id:
        return None
    session = store.get(session_id)
    if session is None:
        return None
    if remaining_ttl(session, datetime.now(timezone.utc)).total_seconds() <= 0:
        return None
    return session.user_id
