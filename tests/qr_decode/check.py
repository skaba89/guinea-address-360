from io import BytesIO
from PIL import Image
import zxingcpp
from app.qr_demo import address_qr

code="DEMO-R001-24"
result=zxingcpp.read_barcode(Image.open(BytesIO(address_qr(code))).convert("RGB"))
assert result is not None and result.text==code, "QR round-trip failed"
print("QR independently decoded")
