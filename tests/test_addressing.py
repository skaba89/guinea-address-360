from decimal import Decimal
import pytest
from app.addressing import metric_number, draft_code

@pytest.mark.parametrize('distance,side,expected', [('24','right',24),('24','left',25),('0','right',2),('0','left',1)])
def test_metric(distance, side, expected):
    assert metric_number(Decimal(distance), side) == expected

@pytest.mark.parametrize('distance', ['-1','NaN','Infinity'])
def test_invalid(distance):
    with pytest.raises(ValueError):
        metric_number(Decimal(distance), 'left')

def test_draft():
    assert draft_code('R001', 24) == 'DEMO-R001-24'
