import httpx
from app.ai_client import check
def test_no_autoapproval(monkeypatch):
    monkeypatch.setenv("GA360_AI_QUALITY_URL","https://example.invalid/quality")
    monkeypatch.setenv("GA360_AI_TOKEN","test")
    with httpx.Client(transport=httpx.MockTransport(lambda r:httpx.Response(200,json={"status":"approved"}))) as c:
        assert check({"lon":0,"lat":0,"synthetic":True},c)=={"status":"review","official":False}
