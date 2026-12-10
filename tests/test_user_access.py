from app.user_access import Principal,can_access
def test_isolation():
    p=Principal('agent-1','agent','kindia')
    assert can_access(p,'capture','kindia')
    assert not can_access(p,'capture','other')
    assert not can_access(p,'review','kindia')
    assert not can_access(Principal('x','agent','kindia',False),'read','kindia')
