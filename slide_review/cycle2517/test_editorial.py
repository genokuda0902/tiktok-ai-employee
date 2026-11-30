import unittest
from PIL import Image, ImageDraw
from editorial import draw_person
class EditorialTest(unittest.TestCase):
 def test_pose(self):
  a=Image.new('RGB',(1080,1920)); b=a.copy()
  draw_person(ImageDraw.Draw(a),'question'); draw_person(ImageDraw.Draw(b),'action')
  self.assertNotEqual(a.tobytes(),b.tobytes())
  self.assertLessEqual(a.getbbox()[3],816)
