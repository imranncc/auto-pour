import unittest
from window import Window

class Review(unittest.TestCase):
    def test_overlap(self):
        w = Window()
        self.assertEqual([w.read(x) for x in [10, 0, 0, 0, 0, 3.333]],
                         [None]*4 + [2, 0.67])
