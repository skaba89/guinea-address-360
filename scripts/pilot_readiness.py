import json,re,sys
REQUIRED=("identity_live","municipal_rls","capture_idempotency","review_integrity","geo_quality","offline_browser","remote_restore","institutional_approval")
def assess(report):
    if not isinstance(report,dict): return {"status":"NO-GO","missing":list(REQUIRED)}
    sha=report.get("commit","")
    evidence=report.get("evidence",{})
    if not isinstance(evidence,dict): evidence={}
    missing=[]
    for key in REQUIRED:
        row=evidence.get(key,{})
        if not isinstance(row,dict) or row.get("result")!="pass" or row.get("commit")!=sha or not isinstance(row.get("reference"),str) or not row["reference"].strip():missing.append(key)
    valid=isinstance(sha,str) and bool(re.fullmatch(r"[a-f0-9]{40}",sha))
    return {"status":"HUMAN_REVIEW_REQUIRED" if valid and not missing else "NO-GO","missing":missing}
if __name__=="__main__":
    with open(sys.argv[1]) as f: result=assess(json.load(f))
    print(json.dumps(result,indent=2))
    sys.exit(0 if result["status"]=="HUMAN_REVIEW_REQUIRED" else 1)
