import unittest
from motion import frames
class MotionTest(unittest.TestCase):
 def test_total(self): self.assertEqual(sum(frames([0,3.2,6.3,25.833333])),775)
 def test_positive(self): self.assertTrue(all(x>0 for x in frames([0,0.1,0.2])))
