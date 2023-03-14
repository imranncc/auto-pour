import unittest
from audit import reset_findings
from pour import Pour

class Review(unittest.TestCase):
    def test_reset_and_conflict(self):
        motor = Pour()
        for _ in range(4):
            self.assertEqual(reset_findings(motor.command(0, False, True), False, True),
                             ['reset during warm-up'])
        both = motor.command(0, True, True)
        self.assertEqual(both, ('forward',))
        self.assertEqual(reset_findings(both, True, True), ['tilt took priority'])
        reset = motor.command(0, False, True)
        self.assertEqual(reset, ('reverse', 'angle 90', 'wait 12 s', 'return'))
        self.assertEqual(reset_findings(reset, False, True), ['no explicit stop before return'])
        self.assertFalse(reset_findings((*reset[:-1], 'stop', 'return'), False, True))
