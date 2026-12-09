import pytest
from app.geojson_demo import point_feature, collection

def test_order():
    assert collection([point_feature('DEMO-1',-12.8,10.1)])['features'][0]['geometry']['coordinates']==[-12.8,10.1]

@pytest.mark.parametrize('lon,lat',[(181,0),(0,91),(float('nan'),0)])
def test_invalid(lon,lat):
    with pytest.raises(ValueError):
        point_feature('DEMO-1',lon,lat)
