from app.layer_quality import validate
import pytest
def test_empty():
    assert validate({"type":"FeatureCollection","features":[]})["official"] is False
    with pytest.raises(ValueError): validate({"type":"bad"})
