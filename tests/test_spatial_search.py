from app.spatial_search import nearby,distance_m
import pytest
def test_nearby():
    assert distance_m((0,0),(0,0))==0
    assert [r['id'] for r in nearby((0,0),[{'id':'far','coordinates':[1,1]},{'id':'near','coordinates':[0,0]}])]==['near']
def test_invalid():
    with pytest.raises(ValueError): distance_m((181,0),(0,0))
