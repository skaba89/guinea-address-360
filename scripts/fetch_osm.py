import argparse,json,urllib.request,urllib.parse
from pathlib import Path
from datetime import datetime,timezone
def query(s,w,n,e):
    if not (-90<=s<n<=90 and -180<=w<e<=180 and n-s<=0.1 and e-w<=0.1): raise ValueError("Invalid or excessive pilot bounds")
    return f'[out:json][timeout:60];(way["building"]({s},{w},{n},{e});way["highway"]({s},{w},{n},{e}););out geom;'
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--bbox",nargs=4,type=float,required=True,metavar=("S","W","N","E"))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    q=query(*a.bbox)
    req=urllib.request.Request("https://overpass-api.de/api/interpreter",data=urllib.parse.urlencode({"data":q}).encode(),headers={"User-Agent":"GuineaAddress360-pilot/0.1"})
    with urllib.request.urlopen(req,timeout=90) as r:
        raw=r.read(20_000_001)
    if len(raw)>20_000_000: raise ValueError("Response exceeds limit")
    data=json.loads(raw)
    if "remark" in data: raise ValueError("Incomplete Overpass response")
    with a.output.open("x") as f: json.dump({"source":"OpenStreetMap contributors","license":"ODbL","retrieved_at":datetime.now(timezone.utc).isoformat(),"bbox":a.bbox,"raw":data},f)
if __name__=="__main__": main()
