import unittest
from labels import canonical


class Case(unittest.TestCase):
    def test_aliases(self):
        items = canonical(['HOLDER', 'Holder BTM eng drawing', 'HOLDER TOP'])
        self.assertEqual(set(items), {'holder', 'holder bottom', 'holder top'})
        with self.assertRaises(ValueError):
            canonical(['ProcessingUnit', 'processing unit'])
