from app.batch_addressing import propose_batch
def test_collision():
    rows=propose_batch('R001',[{'id':'a','distance_m':24,'side':'right'},{'id':'b','distance_m':24,'side':'right'}])
    assert all(r['status']=='conflict' and not r['official'] for r in rows)
def test_parity():
    rows=propose_batch('R001',[{'id':'a','distance_m':24,'side':'right'},{'id':'b','distance_m':24,'side':'left'}])
    assert {r['number'] for r in rows}=={24,25}
