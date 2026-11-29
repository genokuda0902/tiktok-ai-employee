import unittest

def validate(rows, bounds):
    return len(bounds) == len(rows)+1 and all(a<b for a,b in zip(bounds,bounds[1:]))

class StoryTest(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(validate([['title','caption']], [0,3]))
    def test_invalid(self):
        self.assertFalse(validate([['title','caption']], [3,0]))

if __name__ == '__main__':
    unittest.main()
