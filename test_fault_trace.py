import unittest
from demo import trace, json, Path


class Case(unittest.TestCase):
    def test_fault_trace(self):
        rows = json.loads(Path('examples/limit.json').read_text())
        self.assertEqual(list(trace(rows))[-2:], ['46 extend -> extend | angle 90', '47 extend -> fault | limit exceeded 95'])
        with self.assertRaises(RuntimeError):
            list(trace(rows + [[1, {'tilt': True, 'sample': 110}]]))
