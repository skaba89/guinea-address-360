import re
from io import BytesIO
import qrcode

def address_qr(code: str) -> bytes:
    if not re.fullmatch(r'DEMO-[A-Z0-9-]{1,40}-[1-9][0-9]{0,8}', code):
        raise ValueError('Experimental address required')
    out = BytesIO()
    qrcode.make(code).save(out, format='PNG')
    return out.getvalue()
