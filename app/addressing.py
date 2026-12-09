import re
from decimal import Decimal, ROUND_HALF_UP

def metric_number(distance_m: Decimal, side: str) -> int:
    if not distance_m.is_finite() or distance_m < 0 or side not in ('left', 'right'):
        raise ValueError('Invalid distance or side')
    # Prototype convention: left odd, right even; subject to municipal validation.
    parity = 1 if side == 'left' else 0
    n = int(((distance_m - parity) / 2).quantize(Decimal('1'), rounding=ROUND_HALF_UP)) * 2 + parity
    return max(1 if parity else 2, n)

def draft_code(road: str, number: int) -> str:
    if not re.fullmatch(r'[A-Z0-9-]{1,40}', road) or number < 1:
        raise ValueError('Invalid road or number')
    return f'DEMO-{road}-{number}'
