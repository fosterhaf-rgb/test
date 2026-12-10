from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class Session:
    id: str
    tenant_id: str
    user_id: str
    expires_at: datetime


class SessionStore:
    def get(self, session_id: str) -> Session | None:
        raise NotImplementedError

    def save(self, session: Session) -> None:
        raise NotImplementedError


class MemoryStore(SessionStore):
    def __init__(self) -> None:
        self._sessions: dict[str, Session] = {}

    def get(self, session_id: str) -> Session | None:
        return self._sessions.get(session_id)

    def save(self, session: Session) -> None:
        self._sessions[f"{session.tenant_id}:{session.id}"] = session


def remaining_ttl(session: Session, now: datetime) -> timedelta:
    return session.expires_at - now
