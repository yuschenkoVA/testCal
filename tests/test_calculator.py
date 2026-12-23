import unittest
from src import calculator


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(5,3),8)
    def test_minus(self):
        self.assertEqual(minus(6,5), 1)
    def test_umno(self):
        self.assertEqual(umno(4,2),8)
    def test_dilenie(self):
        self.asserEqual(dilenie(6,3),2)
    def test_dilenie_zero(self):
        self.asserRaise(test_dilenie_zero):
            dilenie(10,0)