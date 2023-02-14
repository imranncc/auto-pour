import unittest
from decimal import Decimal as D
import csv


class Case(unittest.TestCase):
    def test_baseline(self):
        with open('examples/measurements.csv') as stream:
            row = list(csv.DictReader(stream))[1]
        offset = D('3.5')
        reference = D(row['reference'])
        self.assertEqual(reference - offset, D('11.5'))
        residual = D(row['reported']) - reference
        self.assertEqual((residual, residual - offset), (D('1.1'), D('-2.4')))
