import unittest
from app import calculate_total

class paymentTests(unittest.TestCase):

    def test_calculate_total(self):
        self.assertEqual(
            calculate_total(100,10),
            110
        )

if __name__=="__main__":
    unittest.main()

