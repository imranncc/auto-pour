import unittest
from samples import pairs
from statistics import mean


class Case(unittest.TestCase):
    def test_sampling(self):
        a, b = zip(*pairs([60, 110] * 5))
        self.assertEqual((mean(a), mean(b)), (60, 110))
        with self.assertRaises(ValueError):
            list(pairs([1]))
