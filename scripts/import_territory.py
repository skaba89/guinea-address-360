import argparse,json,hashlib
from pathlib import Path
from datetime import date
from app.osm_import import import_features

def prepare(raw, source_date, source_uri):
    date.fromisoformat(source_date)
    if not source_uri.startswith("https://"):
        raise ValueError("Source URI required")
    result=import_features(json.loads(raw),source_date)
    result["provenance"]={"uri":source_uri,"sha256":hashlib.sha256(raw).hexdigest(),"license":"ODbL","status":"pending_validation"}
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--source-date",required=True);p.add_argument("--source-uri",required=True)
    a=p.parse_args()
    with a.output.open("x",encoding="utf-8") as f:
        json.dump(prepare(a.input.read_bytes(),a.source_date,a.source_uri),f,ensure_ascii=False,indent=2)
if __name__=="__main__": main()
