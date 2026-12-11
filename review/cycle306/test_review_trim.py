import unittest
from review_trim import filter_graph

class TestHook(unittest.TestCase):
    def test_window(self):
        self.assertIn("lt(t,3.3)", filter_graph())
    def test_invalid(self):
        for value in (0, -1, 6):
            with self.assertRaises(ValueError): filter_graph(value)

if __name__ == '__main__': unittest.main()
