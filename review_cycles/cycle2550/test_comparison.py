import unittest
from comparison import values,draw
from PIL import Image
class ComparisonTest(unittest.TestCase):
 def test_values(self): self.assertEqual(values({'actual':12,'target':20}),(12,20,8))
 def test_invalid(self):
  with self.assertRaises(ValueError): values({'actual':21,'target':20})
 def test_bar(self):
  im=Image.new('RGB',(1080,1920));draw(im,{'actual':12,'target':20});self.assertEqual(im.getpixel((400,595)),(131,232,208));self.assertEqual(im.getpixel((800,595)),(51,70,90))
