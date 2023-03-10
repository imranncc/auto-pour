import unittest
from pour import Pour

class Review(unittest.TestCase):
    def test_reset_sequence(self):
        motor = Pour()
        for _ in range(4):
            motor.command(20)
        self.assertEqual(motor.command(20, False, True),
                         ('reverse', 'angle 90', 'wait 12 s', 'return'))

    def test_hold_and_release(self):
        motor = Pour()
        for _ in range(4):
            self.assertEqual(motor.command(1, True), ())
        self.assertEqual(motor.command(1, True), ('forward',))
        self.assertEqual(motor.command(1), ('stop',))
