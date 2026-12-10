from app.overpass_convert import convert
def test_conversion():
    d={"license":"ODbL","retrieved_at":"2026-12-10","raw":{"elements":[{"type":"way","id":1,"tags":{"highway":"residential"},"geometry":[{"lon":0,"lat":0},{"lon":1,"lat":1}]}]}}
    assert convert(d)["features"][0]["properties"]["status"]=="pending_validation"
