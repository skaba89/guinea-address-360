from io import BytesIO
from zipfile import ZipFile
from app.plate_batch import export_plates
import pytest
def test_export():
    with ZipFile(BytesIO(export_plates(['DEMO-R001-24','DEMO-R001-26']))) as z:
        assert len(z.namelist())==2
        assert b'NON OFFICIELLE' in z.read('DEMO-R001-24.svg')
@pytest.mark.parametrize('codes',[[],['DEMO-R001-24']*2,['../bad']])
def test_bad(codes):
    with pytest.raises(ValueError): export_plates(codes)
