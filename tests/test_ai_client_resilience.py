import httpx
import pytest
from app.ai_client import check
@pytest.mark.parametrize("status,body",[(503,{}),(200,{"status":"approved"}),(200,["unexpected"])])
def test_fail_closed(monkeypatch,status,body):
    monkeypatch.setenv("GA360_AI_QUALITY_URL","https://example.invalid/quality")
    monkeypatch.setenv("GA360_AI_TOKEN","test")
    with httpx.Client(transport=httpx.MockTransport(lambda r:httpx.Response(status,json=body))) as c:
        assert check({"lon":0,"lat":0,"synthetic":True},c)=={"status":"review","official":False}
def test_timeout(monkeypatch):
    monkeypatch.setenv("GA360_AI_QUALITY_URL","https://example.invalid/quality")
    monkeypatch.setenv("GA360_AI_TOKEN","test")
    def timeout(r): raise httpx.ReadTimeout("timeout")
    with httpx.Client(transport=httpx.MockTransport(timeout)) as c:
        assert check({"lon":0,"lat":0,"synthetic":True},c)=={"status":"review","official":False}
