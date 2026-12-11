import json
from urllib.request import urlopen
from datetime import datetime,timezone
def monitor():
    try:
        with urlopen("http://127.0.0.1:8086/healthz",timeout=5) as r:
            healthy=r.status==200 and json.load(r).get("status")=="ok"
    except (OSError,ValueError): healthy=False
    print(json.dumps({"timestamp":datetime.now(timezone.utc).isoformat(),"healthy":healthy}))
    return 0 if healthy else 1
if __name__=="__main__": raise SystemExit(monitor())
