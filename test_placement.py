import unittest
from placement import Placement

class Review(unittest.TestCase):
    def test_exact_boundary(self):
        gate = Placement()
        self.assertEqual([gate.observe(65) for _ in range(8)], ['dark']*4 + ['green']*4)
        self.assertFalse(gate.ready)
        gate.observe(65)
        self.assertTrue(gate.ready)

    def test_interruption(self):
        gate = Placement()
        for _ in range(8):
            gate.observe(65)
        self.assertEqual(gate.observe(66), 'red')
        for _ in range(4):
            gate.observe(60)
        self.assertFalse(gate.ready)
        gate.observe(60)
        self.assertTrue(gate.ready)
