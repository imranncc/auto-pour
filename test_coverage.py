import unittest
from parts import gaps


class Case(unittest.TestCase):
    def test_coverage(self):
        r = gaps(dict(parts=['holder', 'crossbar'], drawings=['track', 'crossbar'], embedded=[]))
        self.assertEqual(r['drawings without parts'], ['track'])
        self.assertEqual(r['parts without drawings'], ['holder'])
