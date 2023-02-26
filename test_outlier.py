import unittest
from placement import Placement


class Case(unittest.TestCase):
    def test_outlier(self):
        g = Placement()
        for _ in range(8):
            g.observe(65)
        self.assertEqual([g.observe(x) for x in [70]+[65]*8], ['red']*5+['green']*4)
        self.assertFalse(g.ready)
        g.observe(65)
        self.assertTrue(g.ready)
