from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from app.plate import render_plate

def export_plates(codes):
    codes=list(codes)
    if not 1<=len(codes)<=100 or len(set(codes))!=len(codes):
        raise ValueError("Invalid batch")
    buf=BytesIO()
    with ZipFile(buf,"w",ZIP_DEFLATED) as z:
        for code in codes:
            svg=render_plate(code)
            z.writestr(code+".svg",svg)
    return buf.getvalue()
