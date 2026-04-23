import unittest
from app.order_total import calculate_order_total


class TestCalculateOrderTotal(unittest.TestCase):

    def test_with_discount(self):
        self.assertEqual(calculate_order_total(1000, 10, 50), 950.0)

    def test_without_discount(self):
        self.assertEqual(calculate_order_total(500, 0, 100), 600.0)

    def test_with_big_discount(self):
        self.assertEqual(calculate_order_total(200, 25, 40), 190.0)

    def test_negative_order_total(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-100, 10, 50)

    def test_negative_discount(self):
        with self.assertRaises(ValueError):
            calculate_order_total(100, -10, 50)

    def test_negative_delivery(self):
        with self.assertRaises(ValueError):
            calculate_order_total(100, 10, -50)

    def test_discount_over_100(self):
        with self.assertRaises(ValueError):
            calculate_order_total(100, 150, 50)


if __name__ == "__main__":
    unittest.main()