import unittest
from measure import delta, csv

class Review(unittest.TestCase):
    def test_sign_and_scale(self):
        with open('examples/measurements.csv') as stream:
            self.assertEqual([float(delta(r)) for r in csv.DictReader(stream)],
                             [-0.4, 1.1, -0.8])

    def test_unknown_unit(self):
        with self.assertRaises(KeyError):
            delta(dict(unit='m', reported='1', reference='0'))
