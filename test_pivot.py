import unittest
from math import hypot


class Case(unittest.TestCase):
    def test_pivot(self):
        def displacement(offset):
            return hypot(0 - offset, offset - 0)
        self.assertEqual(displacement(0), 0)
        self.assertAlmostEqual(displacement(10), 14.1421356, places=6)
