import unittest
from extension import Extension


class Case(unittest.TestCase):
    def test_startup(self):
        request = Extension().request(120)
        self.assertEqual(int(request.split()[1])-90, -175)
