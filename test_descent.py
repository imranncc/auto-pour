import unittest
from math import asin, degrees
import csv


class Case(unittest.TestCase):
    def test_descent(self):
        with open('examples/measurements.csv') as stream:
            drop = 10 * float(list(csv.DictReader(stream))[2]['reported'])
        self.assertAlmostEqual(drop, 99.2)
        self.assertEqual([round(degrees(asin(drop / r))) for r in (99.2, 198.4)], [90, 30])
