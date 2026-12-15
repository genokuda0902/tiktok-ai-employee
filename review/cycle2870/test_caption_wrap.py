import unittest
from caption_wrap import wrap_caption
class TestWrap(unittest.TestCase):
 def test_break(self): self.assertEqual(wrap_caption('仕事ができる人は、\n質問が違う。',len,13),['仕事ができる人は、','質問が違う。'])
 def test_punctuation(self): self.assertEqual(wrap_caption('あいうえ。',len,4),['あいう','え。'])
 def test_width(self): self.assertTrue(all(len(x)<=5 for x in wrap_caption('まず、目標を確認する。',len,5)))
if __name__=='__main__': unittest.main()
