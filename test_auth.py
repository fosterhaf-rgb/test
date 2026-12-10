from datetime import datetime, timedelta, timezone
from auth import authenticate
from store import MemoryStore, Session


def test_authenticate_valid_session():
    store = MemoryStore()
    store.save(
        Session(
            id="tok-1",
            tenant_id="tenant-a",
            user_id="user-1",
            expires_at=datetime.now(timezone.utc) + timedelta(hours=1),
        )
    )
    assert authenticate(store, {"X-Session-ID": "tok-1"}) == "user-1"
