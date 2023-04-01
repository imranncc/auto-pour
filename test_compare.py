import unittest
from compare import first, trace, json, Path


class Case(unittest.TestCase):
    def test_compare(self):
        a,b = [list(trace(json.loads(Path('examples', k+'.json').read_text()))) for k in ('cycle','limit')]
        self.assertEqual(first(a,b)[0], 15)
        self.assertEqual(first(a,a[:-1]), (23, a[-1], None))
        self.assertIsNone(first(a,a))
