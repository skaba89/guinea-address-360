from scripts.pilot_evidence import evaluate, REQUIRED

def test_missing():
    assert not evaluate({"commit":"a"*40,"evidence":{}})

def test_complete():
    report={"commit":"a"*40,"evidence":{k:{"result":"pass","artifact":"test-log"} for k in REQUIRED}}
    assert evaluate(report)
    report["evidence"]["qr_decode"]["result"]="fail"
    assert not evaluate(report)
