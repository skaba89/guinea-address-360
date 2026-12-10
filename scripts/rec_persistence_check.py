import json,os,subprocess
from uuid import uuid4
from urllib.request import Request,urlopen
BASE="http://127.0.0.1:8086"
def send(data):
    req=Request(BASE+"/v1/demo/captures",data=json.dumps(data).encode(),headers={"Content-Type":"application/json","Authorization":"Bearer "+os.environ["GA360_DEMO_TOKEN"]})
    with urlopen(req,timeout=10) as r:return json.load(r)
if __name__=="__main__":
    d={"id":str(uuid4()),"lon":-12.86,"lat":10.06,"synthetic":True}
    assert send(d)["status"]=="created"
    p=subprocess.run(["docker","compose","-f","compose.mvp.yml","exec","-T","db","psql","-U","ga360","-d","ga360","-Atc","SELECT count(*) FROM geo.demo_capture WHERE id='"+d["id"]+"'"],check=True,capture_output=True,text=True)
    assert p.stdout.strip()=="1"
    assert send(d)["status"]=="duplicate"
    print("Capture API to PostGIS and idempotence verified")
