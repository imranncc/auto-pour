import unittest
from window import Window

class Review(unittest.TestCase):
    def test_overlap(self):
        w = Window()
        self.assertEqual([w.read(x) for x in [10, 0, 0, 0, 0, 3.333]],
                         [None]*4 + [2, 0.67])

    def test_bad_sample_does_not_advance(self):
        w = Window()
        for bad in [None, True, float('nan'), float('inf')]:
            with self.assertRaises(ValueError):
                w.read(bad)
        self.assertIsNone(w.read(8))
