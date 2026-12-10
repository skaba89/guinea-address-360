import os,time,statistics
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
from urllib.parse import urlparse

BASE=os.getenv("GA360_BASE_URL","http://127.0.0.1:8086").rstrip("/")
if urlparse(BASE).hostname not in ("127.0.0.1","localhost"):
    raise SystemExit("Local REC only")

def request(_):
    start=time.monotonic()
    with urlopen(BASE+"/healthz",timeout=5) as r:
        if r.status!=200: raise RuntimeError("Unexpected status")
        r.read()
    return (time.monotonic()-start)*1000

if __name__=="__main__":
    with ThreadPoolExecutor(max_workers=8) as pool:
        times=list(pool.map(request,range(100)))
    p95=statistics.quantiles(times,n=100)[94]
    print(f"requests=100 errors=0 p95_ms={p95:.2f}")
    if p95>2000: raise SystemExit("REC smoke latency exceeded")
