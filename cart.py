"""Small shopping-cart calculation for classroom CI testing."""
from decimal import Decimal

DISCOUNT_THRESHOLD = Decimal("5000")
DISCOUNT_RATE = Decimal("0.10")


def total(unit_price, quantity):
    if unit_price < 0 or quantity < 0:
        raise ValueError('Price and quantity must be non-negative')
    return unit_price * quantity


def apply_discount(amount):
    """Return amount with the bulk discount applied when above the threshold."""
    if not isinstance(amount, Decimal):
        raise TypeError("Amount must be a Decimal")
    if not amount.is_finite():
        raise ValueError("Amount must be finite")
    if amount < 0:
        raise ValueError("Amount must be non-negative")
    if amount > DISCOUNT_THRESHOLD:
        return amount * (1 - DISCOUNT_RATE)
    return amount


def total_with_discount(unit_price, quantity):
    """Return total(unit_price, quantity) with the bulk discount applied."""
    for value in (unit_price, quantity):
        if isinstance(value, bool) or not isinstance(value, (int, Decimal)):
            raise TypeError("unit_price and quantity must be int or Decimal")
    return apply_discount(Decimal(total(unit_price, quantity)))
