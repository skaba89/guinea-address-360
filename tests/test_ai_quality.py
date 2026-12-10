from app.ai_quality import quality_input,interpret
import pytest
def test_fail_closed():
    assert interpret({"status":"approved"})=={"status":"review","official":False}
    with pytest.raises(ValueError): quality_input({"lon":0,"lat":0})
    assert quality_input({"lon":0,"lat":0,"synthetic":True})["official"] is False
