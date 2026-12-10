import json
import os
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from uuid import uuid4

BASE=os.getenv("GA360_BASE_URL","http://127.0.0.1:8086").rstrip("/")
TOKEN=os.environ["GA360_DEMO_TOKEN"]
def request(path, data=None, token=None):
    headers={"Content-Type":"application/json"}
    if token: headers["Authorization"]="Bearer "+token
    req=Request(BASE+path,data=None if data is None else json.dumps(data).encode(),headers=headers)
    try:
        with urlopen(req,timeout=10) as r:
            return r.status,r.read()
    except HTTPError as e:
        return e.code,e.read()

def run():
    assert request("/healthz")[0]==200
    assert request("/web/hub.html")[0]==200
    data={"id":str(uuid4()),"lon":-12.86,"lat":10.06,"synthetic":True}
    assert request("/v1/demo/captures",data)[0]==401
    status,body=request("/v1/demo/captures",data,TOKEN)
    assert status==200 and json.loads(body)["status"]=="created"
    status,body=request("/v1/demo/captures",data,TOKEN)
    assert status==200 and json.loads(body)["status"]=="duplicate"
    assert request("/v1/demo/captures",dict(data,lon=-12.85),TOKEN)[0]==409
    print("API smoke passed; full MVP qualification still required")
if __name__=="__main__": run()
