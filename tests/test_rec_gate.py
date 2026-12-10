from scripts.rec_gate import evaluate,REQUIRED
def test_gate():
    assert not evaluate({})
    report={"commit":"a"*40,"evidence":{k:{"result":"pass","artifact":"https://github.com/skaba89/guinea-address-360/actions/runs/1","timestamp":"2026-12-10T00:00:00+00:00"} for k in REQUIRED}}
    assert evaluate(report)
    report["evidence"]["identity"]["result"]="fail"
    assert not evaluate(report)
