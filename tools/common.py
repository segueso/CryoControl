from decimal import Decimal

def check_range(query: Decimal, lower: Decimal, upper: Decimal):
    if lower <= query <= upper:
        return True
    else:
        return False