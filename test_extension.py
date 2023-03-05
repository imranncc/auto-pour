import unittest
from extension import Extension

class Review(unittest.TestCase):
    def test_warmup_and_equality(self):
        lift = Extension()
        self.assertEqual([lift.request(100) for _ in range(5)],
                         ['angle -85', 'angle -80', 'angle -75', 'angle -70', 'angle -65'])
        self.assertEqual(lift.request(101), 'tilt enabled')

    def test_overtravel(self):
        lift = Extension()
        for _ in range(36):
            result = lift.request(0)
        self.assertEqual(result, 'angle 90')
        self.assertEqual(lift.request(0), 'limit exceeded 95')
