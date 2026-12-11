from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.secure_capture_routes import router
from app.identity_routes import require_principal
from app.user_access import Principal
from uuid import uuid4
def test_unconfigured(monkeypatch):
    monkeypatch.delenv("GA360_MUNICIPAL_DATABASE_URL",raising=False)
    a=FastAPI();a.include_router(router)
    a.dependency_overrides[require_principal]=lambda:Principal("u","agent",str(uuid4()))
    assert TestClient(a).post("/v1/municipal/captures",json={"id":str(uuid4()),"lon":0,"lat":0,"synthetic":True}).status_code==503
