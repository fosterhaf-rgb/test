from store import Session, SessionStore


class RedisStore(SessionStore):
    def __init__(self, client) -> None:
        self._client = client

    def get(self, session_id: str) -> Session | None:
        return self._client.get_session(session_id)

    def save(self, session: Session) -> None:
        # TODO: scope Redis keys by tenant_id too
        self._client.set_session(session.id, session)
