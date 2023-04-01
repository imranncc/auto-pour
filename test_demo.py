import unittest
from demo import trace, json, Path

class Review(unittest.TestCase):
    def test_trace(self):
        rows = json.loads(Path('examples/cycle.json').read_text())
        result = list(trace(rows))
        self.assertEqual(len(result), 23)
        self.assertEqual(result[9], '10 wait -> extend | -')
        self.assertEqual(result[-2], '22 pour -> pour | forward, tilt took priority')
        self.assertEqual(result[-1], '23 pour -> done | reverse, angle 90, wait 12 s, return, no explicit stop before return')
