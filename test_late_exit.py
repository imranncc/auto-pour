import unittest
from extension import Extension


class Case(unittest.TestCase):
    def test_late_exit(self):
        x = Extension()
        for _ in range(36):
            x.request(100)
        self.assertEqual(x.request(101), 'tilt enabled')
        self.assertEqual(x.angle, 90)
