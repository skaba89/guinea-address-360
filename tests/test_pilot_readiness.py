from scripts.pilot_readiness import assess,REQUIRED
def test_fail_closed():
    assert assess({})["status"]=="NO-GO"
    sha="a"*40
    r={"commit":sha,"evidence":{k:{"result":"pass","commit":sha,"reference":"evidence"} for k in REQUIRED}}
    assert assess(r)["status"]=="HUMAN_REVIEW_REQUIRED"
    r["evidence"]["municipal_rls"]["commit"]="b"*40
    assert assess(r)["status"]=="NO-GO"
