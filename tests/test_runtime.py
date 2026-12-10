from fastapi.testclient import TestClient
from app.main import app
def test_runtime():
    c=TestClient(app)
    assert c.get('/').status_code==200
    assert c.get('/web/hub.html').status_code==200
    assert c.get('/field/capture.html').status_code==200
    assert c.get('/v1/demo/features').status_code==200
    assert c.post('/v1/demo/captures',json={}).status_code in (401,503)
