import unittest
from replay import Replay


class Case(unittest.TestCase):
    def test_restart(self):
        r = Replay()
        for _ in range(9):
            r.poll(60)
        r.poll(lift=True)
        for _ in range(5):
            r.poll(110, reset=True)
        for _ in range(4):
            r.poll(10)
        self.assertEqual(r.poll(10), ('stop',))
        self.assertEqual(r.phase, 'pour')
