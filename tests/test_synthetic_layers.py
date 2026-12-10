import json
from pathlib import Path

def test_demo_layers():
    data=json.loads((Path(__file__).resolve().parents[1]/'data/synthetic/kindia.geojson').read_text())
    assert data['type']=='FeatureCollection'
    assert {f['properties']['kind'] for f in data['features']}=={'road','building'}
    for feature in data['features']:
        assert feature['id'].startswith('DEMO-')
        assert feature['properties']['status']=='synthetic'
    ring=data['features'][1]['geometry']['coordinates'][0]
    assert ring[0]==ring[-1]
