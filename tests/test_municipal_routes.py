from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.municipal_routes import router
from app.identity_routes import require_principal
from app.user_access import Principal
from uuid import uuid4
def test_unconfigured(monkeypatch):
    monkeypatch.delenv("GA360_MUNICIPAL_DATABASE_URL",raising=False)
    app=FastAPI();app.include_router(router)
    app.dependency_overrides[require_principal]=lambda:Principal("u","reviewer",str(uuid4()))
    assert TestClient(app).post(f"/v1/municipal/addresses/{uuid4()}/decision",json={"decision":"rejected","reason":"test"}).status_code==503
