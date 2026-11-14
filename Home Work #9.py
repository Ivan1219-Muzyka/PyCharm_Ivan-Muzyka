def calculate_discount(price, discount_percent):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid discount percentage")

    result = price - (price * discount_percent / 100)
    return result

assert calculate_discount(200.0, 15.0) == 170.0
assert calculate_discount(100.0, 0.0) == 100.0
assert calculate_discount(100.0, 100.0) == 0.0
assert calculate_discount(50.0, 20.0) == 40.0

try:
    calculate_discount(-10.0, 15.0)
    assert False
except ValueError:
    pass

try:
    calculate_discount(100.0, 120.0)
    assert False
except ValueError:
    pass

print("All tests passed successfully")

