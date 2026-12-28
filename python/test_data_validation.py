
import unittest
from error_logging import validate_order


class TestOrderValidation(unittest.TestCase):

    def test_valid_order(self):
        order = {
            "OrderID": "ORD1001",
            "Quantity": "2",
            "UnitPrice": "750.00"
        }
        self.assertTrue(validate_order(order))

    def test_invalid_quantity(self):
        order = {
            "OrderID": "ORD1002",
            "Quantity": "0",
            "UnitPrice": "500.00"
        }
        self.assertFalse(validate_order(order))

    def test_negative_price(self):
        order = {
            "OrderID": "ORD1003",
            "Quantity": "2",
            "UnitPrice": "-100.00"
        }
        self.assertFalse(validate_order(order))

    def test_missing_quantity(self):
        order = {
            "OrderID": "ORD1004",
            "UnitPrice": "500.00"
        }
        self.assertFalse(validate_order(order))


if __name__ == "__main__":
    unittest.main()
