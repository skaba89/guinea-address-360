from fastapi.testclient import TestClient
from app.draft_api import api
client=TestClient(api)

def test_proposal():
    r=client.post('/v1/demo/proposals',json={'road':'R001','distance_m':24,'side':'right'})
    assert r.status_code==200 and r.json()['code']=='DEMO-R001-24' and not r.json()['official']

def test_bad():
    assert client.post('/v1/demo/proposals',json={'road':'R001','distance_m':-1,'side':'right'}).status_code==422
