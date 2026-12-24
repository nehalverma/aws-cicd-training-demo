import unittest
from decimal import Decimal

import cart
from cart import total, apply_discount, total_with_discount


class CartTests(unittest.TestCase):
    def test_two_items(self):
        self.assertEqual(total(500, 2), 1000)

    def test_empty_cart(self):
        self.assertEqual(total(500, 0), 0)

    def test_reject_negative_price(self):
        with self.assertRaises(ValueError):
            total(-100, 1)


class DiscountTests(unittest.TestCase):
    def test_threshold_constant(self):
        self.assertIsInstance(cart.DISCOUNT_THRESHOLD, Decimal)
        self.assertEqual(cart.DISCOUNT_THRESHOLD, Decimal("5000"))

    def test_rate_constant(self):
        self.assertIsInstance(cart.DISCOUNT_RATE, Decimal)
        self.assertEqual(cart.DISCOUNT_RATE, Decimal("0.10"))

    def test_discount_at_threshold_is_unchanged(self):
        result = apply_discount(Decimal("5000"))
        self.assertIsInstance(result, Decimal)
        self.assertEqual(result, Decimal("5000"))

    def test_discount_just_above_threshold(self):
        self.assertAlmostEqual(apply_discount(Decimal("5001")), Decimal("4500.90"), places=2)

    def test_discount_6000(self):
        self.assertAlmostEqual(apply_discount(Decimal("6000")), Decimal("5400"), places=2)

    def test_no_discount_for_1000(self):
        self.assertEqual(apply_discount(Decimal("1000")), Decimal("1000"))

    def test_zero_amount(self):
        self.assertEqual(apply_discount(Decimal("0")), Decimal("0"))

    def test_reject_negative_amount(self):
        with self.assertRaises(ValueError):
            apply_discount(Decimal("-1"))

    def test_reject_invalid_amounts(self):
        invalid = [5001.0, "5001", None,
                   Decimal("NaN"), Decimal("Infinity"), Decimal("-Infinity")]
        for value in invalid:
            with self.subTest(value=value):
                with self.assertRaises((TypeError, ValueError)):
                    apply_discount(value)

    def test_total_with_discount_2500_x_3(self):
        result = total_with_discount(2500, 3)
        self.assertIsInstance(result, Decimal)
        self.assertAlmostEqual(result, Decimal("6750"), places=2)

    def test_total_with_discount_500_x_2(self):
        self.assertEqual(total_with_discount(500, 2), 1000)

    def test_total_with_discount_rejects_negative_price(self):
        with self.assertRaises(ValueError):
            total_with_discount(-100, 1)

    def test_total_with_discount_rejects_negative_quantity(self):
        with self.assertRaises(ValueError):
            total_with_discount(100, -1)

    def test_total_with_discount_product_exactly_5000(self):
        self.assertEqual(total_with_discount(2500, 2), Decimal("5000"))

    def test_total_with_discount_product_5001(self):
        self.assertAlmostEqual(total_with_discount(5001, 1), Decimal("4500.90"), places=2)

    def test_total_with_discount_zero_price_or_quantity(self):
        self.assertEqual(total_with_discount(0, 5), 0)
        self.assertEqual(total_with_discount(5, 0), 0)


if __name__ == '__main__':
    unittest.main()
