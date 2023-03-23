import unittest
from replay import Replay

class Review(unittest.TestCase):
    def ready(self):
        r = Replay()
        for _ in range(9):
            r.poll(65, lift=True, tilt=True)
        self.assertEqual(r.phase, 'wait')
        r.poll(tilt=True)
        self.assertEqual(r.phase, 'wait')
        r.poll(lift=True)
        return r

    def test_phase_isolation(self):
        r = self.ready()
        for _ in range(4):
            r.poll(110, tilt=True)
        self.assertEqual(r.phase, 'extend')
        self.assertEqual(r.poll(110), ('tilt enabled',))
        for _ in range(4):
            self.assertEqual(r.poll(1, tilt=True), ())
        self.assertEqual(r.poll(1, tilt=True), ('forward',))
        self.assertEqual(r.poll(1), ('stop',))
        self.assertIn('no explicit stop before return', r.poll(1, reset=True))
        self.assertEqual(r.phase, 'done')
        with self.assertRaises(RuntimeError):
            r.poll(1)

    def test_fault_is_terminal(self):
        r = self.ready()
        for _ in range(37):
            r.poll(0)
        self.assertEqual(r.phase, 'fault')
        with self.assertRaises(RuntimeError):
            r.poll(120)
