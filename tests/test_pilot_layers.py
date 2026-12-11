from scripts.prepare_pilot_layers import package
def test_package():
    r=package(b'{"license":"ODbL","retrieved_at":"2026-12-11","raw":{"elements":[]}}')
    assert r["provenance"]["official"] is False
    assert len(r["provenance"]["sha256"])==64
