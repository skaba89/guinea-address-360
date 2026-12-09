from app.permissions import allowed

def test_scope():
    assert allowed('agent','capture','a','a')
    assert not allowed('agent','capture','a','b')
    assert not allowed('agent','review','a','a')
    assert not allowed('unknown','read','a','a')
    assert not allowed('reviewer','read','','')
