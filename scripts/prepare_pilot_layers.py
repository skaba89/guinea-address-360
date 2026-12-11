import argparse,json,hashlib
from pathlib import Path
from app.geo_pipeline import prepare_layers
def package(raw):
    result=prepare_layers(json.loads(raw))
    result["provenance"]["sha256"]=hashlib.sha256(raw).hexdigest()
    result["provenance"]["official"]=False
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("input",type=Path);p.add_argument("output",type=Path);a=p.parse_args()
    result=package(a.input.read_bytes())
    with a.output.open("x",encoding="utf-8") as f:json.dump(result,f,ensure_ascii=False)
