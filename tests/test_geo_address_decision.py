from app.geo_address_decision import propose_from_candidates
def test_ambiguity():
    a={"offset_m":2,"distance_m":24,"road_code":"R001"}
    assert propose_from_candidates([a,dict(a,offset_m=3)],"right")["status"]=="ambiguous"
    assert propose_from_candidates([a],"right")["code"]=="DEMO-R001-24"
    assert propose_from_candidates([],"right")["status"]=="no_candidate"
