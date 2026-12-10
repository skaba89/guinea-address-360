import json,sys,re
from datetime import datetime
REQUIRED={"api_postgis","browser_offline","qr_decode","restore","rls_app","identity","territory_provenance","load"}
def evaluate(report):
    if not isinstance(report,dict) or not re.fullmatch(r"[a-f0-9]{40}",str(report.get("commit",""))): return False
    evidence=report.get("evidence")
    if not isinstance(evidence,dict): return False
    for name in REQUIRED:
        row=evidence.get(name)
        if not isinstance(row,dict) or row.get("result")!="pass" or not str(row.get("artifact","")).startswith("https://github.com/skaba89/guinea-address-360/actions/runs/"): return False
        try:
            if datetime.fromisoformat(row["timestamp"]).tzinfo is None: return False
        except (KeyError,ValueError,TypeError): return False
    return True
if __name__=="__main__":
    ok=evaluate(json.load(open(sys.argv[1])))
    print("Evidence format complete; human verification required" if ok else "NO-GO: missing evidence")
    sys.exit(0 if ok else 1)
