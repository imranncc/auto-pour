import unittest
from parts import gaps, json, Path

class Review(unittest.TestCase):
    def test_direction(self):
        labels = json.loads(Path('examples/parts.json').read_text())
        self.assertEqual(gaps(labels), {
            'unmatched references': [], 'parts outside matches': ['holder'],
            'drawings without parts': ['dowel', 'pivot', 'track'],
            'parts without drawings': ['holder']})
        labels['parts'].remove('rocker arm')
        self.assertEqual(gaps(labels)['unmatched references'], ['rocker arm'])
