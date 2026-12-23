import unittest
from src import calculator
from src.calculator import minus, dilenie,umno,add
class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(5,3),8)
    def test_minus(self):
        self.assertEqual(minus(6,5), 1)
    def test_umno(self):
        self.assertEqual(umno(4,2),8)
    def test_dilenie(self):
        self.assertEqual(dilenie(6,3),2)
    def test_dilenie_zero(self):
       with self.assertRaises(ZeroDivisionError):
        dilenie(10,0)