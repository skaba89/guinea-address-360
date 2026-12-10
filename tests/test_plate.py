from xml.etree import ElementTree
import pytest
from app.plate import render_plate
def test_plate():
    svg=render_plate('DEMO-R001-24')
    ElementTree.fromstring(svg)
    assert 'NON OFFICIELLE' in svg and 'data:image/png;base64,' in svg
def test_invalid():
    with pytest.raises(ValueError): render_plate('<script>')
