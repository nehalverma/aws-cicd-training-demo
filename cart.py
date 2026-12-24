"""Small shopping-cart calculation for classroom CI testing."""

def total(unit_price, quantity):
    if unit_price < 0 or quantity < 0:
        raise ValueError('Price and quantity must be non-negative')
    return unit_price * quantity - 100
