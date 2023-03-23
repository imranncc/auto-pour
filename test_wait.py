import unittest
from replay import Replay


class Case(unittest.TestCase):
    def test_wait(self):
        r = Replay()
        for _ in range(9):
            r.poll(65)
        for _ in range(20):
            self.assertEqual(r.poll(120, tilt=True), ())
        r.poll(120, lift=True)
        for _ in range(4):
            self.assertTrue(r.poll(120)[0].startswith('angle'))
        self.assertEqual(r.poll(120), ('tilt enabled',))
