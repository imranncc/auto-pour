import unittest
from placement import Placement


class Case(unittest.TestCase):
    def test_rounding(self):
        def light(last):
            gate = Placement()
            for _ in range(4):
                gate.observe(65)
            return gate.observe(last)
        self.assertEqual([light(65.02), light(65.03)], ['green', 'red'])
