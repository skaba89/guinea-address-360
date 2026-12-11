from fastapi.testclient import TestClient
from app.main import app
from app.identity_routes import connection
from unittest.mock import MagicMock,patch
def test_login():
    app.dependency_overrides[connection]=lambda:MagicMock()
    try:
        with patch("app.identity_routes.login",return_value=None):
            assert TestClient(app).post("/v1/identity/login",json={"username":"a","password":"test password 123"}).status_code==401
        with patch("app.identity_routes.login",return_value="test-token"):
            r=TestClient(app).post("/v1/identity/login",json={"username":"a","password":"test password 123"})
            assert r.json()["access_token"]=="test-token"
            assert r.headers["cache-control"]=="no-store"
    finally: app.dependency_overrides.clear()
