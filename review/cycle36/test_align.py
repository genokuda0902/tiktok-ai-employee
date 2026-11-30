import unittest
from align import command, duration
class TestAlign(unittest.TestCase):
    def test_trim_and_pad(self):
        c=command('a','b',21.533333)
        self.assertIn('apad,atrim=duration=21.533333',c)
        self.assertIn('copy',c)
    def test_invalid(self):
        for n in (0,-1,600):
            with self.assertRaises(ValueError): command('a','b',n)
    def test_same_path(self):
        with self.assertRaises(ValueError): command('a','a',1)
    def test_duration(self):
        self.assertEqual(duration([{'codec_type':'video','duration':'2.5'}],'video'),2.5)
if __name__=='__main__': unittest.main()
