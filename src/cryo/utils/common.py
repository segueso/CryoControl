import os
from decimal import Decimal

def check_range(query: Decimal, lower: Decimal, upper: Decimal):
    if lower <= query <= upper:
        return True
    else:
        return False
    
def icon_path(icon: str='placeholder.png'):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    icon_dir = os.path.join(script_dir, '..', 'gfx', 'icons', icon)
    return icon_dir