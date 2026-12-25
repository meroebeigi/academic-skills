import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from score_candidates import score, WEIGHTS

class ScoringTests(unittest.TestCase):
    # Artificial unit test fixtures, not real candidates.
    def test_full(self):
        self.assertEqual(score(dict.fromkeys(WEIGHTS,1))['score'],100)
    def test_missing(self):
        self.assertIsNone(score({'research':1})['score'])
        self.assertEqual(score({'research':1})['coverage'],30)
    def test_invalid(self):
        with self.assertRaises(ValueError): score({'research':2})

if __name__ == '__main__': unittest.main()
