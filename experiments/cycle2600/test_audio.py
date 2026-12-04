import unittest
from audio import acceptable
class AudioTest(unittest.TestCase):
 def test_pass(self): self.assertTrue(acceptable({'input_i':'-16.21','input_tp':'-1.86'}))
 def test_peak(self): self.assertFalse(acceptable({'input_i':'-16','input_tp':'-1.17'}))
 def test_quiet(self): self.assertFalse(acceptable({'input_i':'-20','input_tp':'-3'}))
if __name__=='__main__': unittest.main()
