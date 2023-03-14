import unittest
from audit import reset_findings


class Case(unittest.TestCase):
    def test_stop_order(self):
        def flagged(commands):
            return bool(reset_findings(commands, False, True))
        self.assertTrue(flagged(('stop','reverse','return')))
        self.assertFalse(flagged(('reverse','stop','return')))
        self.assertTrue(flagged(('reverse','return','stop')))
