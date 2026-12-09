import pytest
from pydantic import ValidationError
from app.proposal import ProposalInput, propose

def test_proposal():
    p = propose(ProposalInput(road='R001', distance_m='24', side='right'))
    assert p == dict(number=24, code='DEMO-R001-24', status='draft', official=False)

@pytest.mark.parametrize('bad', [{'distance_m':'-1'},{'distance_m':'NaN'},{'distance_m':'100001'},{'side':'north'},{'road':'<script>'}])
def test_invalid(bad):
    data = dict(road='R001', distance_m='24', side='right')
    data.update(bad)
    with pytest.raises(ValidationError):
        ProposalInput(**data)
