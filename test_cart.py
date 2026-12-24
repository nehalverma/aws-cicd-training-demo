import unittest
from cart import total


class CartTests(unittest.TestCase):
    def test_two_items(self):
        self.assertEqual(total(500, 2), 1000)

    def test_empty_cart(self):
        self.assertEqual(total(500, 0), 0)

    def test_reject_negative_price(self):
        with self.assertRaises(ValueError):
            total(-100, 1)


if __name__ == '__main__':
    unittest.main()
