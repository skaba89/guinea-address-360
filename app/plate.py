from base64 import b64encode
from html import escape
from app.qr_demo import address_qr

def render_plate(code: str) -> str:
    qr=b64encode(address_qr(code)).decode("ascii")
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="300mm" height="180mm" viewBox="0 0 600 360"><rect width="600" height="360" rx="18" fill="#192d53"/><g fill="white" font-family="sans-serif"><text x="30" y="55" font-size="24">GUINEA ADDRESS 360</text><text x="30" y="105" font-size="20">PLAQUE EXPERIMENTALE</text><text x="30" y="155" font-size="23">{escape(code)}</text><text x="30" y="320" font-size="16">NON OFFICIELLE — DSIG</text></g><image x="370" y="165" width="170" height="170" href="data:image/png;base64,{qr}"/></svg>'
