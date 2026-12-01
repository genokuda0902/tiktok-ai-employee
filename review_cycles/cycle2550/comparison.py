from PIL import ImageDraw, ImageFont
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def values(metrics):
 a,t=metrics['actual'],metrics['target']
 if not 0<=a<=t or t<=0: raise ValueError('invalid metrics')
 return a,t,t-a

def draw(im,metrics):
 a,t,g=values(metrics); d=ImageDraw.Draw(im)
 def text(x,y,s,n,c): d.text((x,y),s,font=ImageFont.truetype(F,n),fill=c)
 for y,label,v,c in [(480,'現状',a,'#83e8d0'),(690,'目標',t,'#ffd18a')]:
  text(100,y,label,48,'white'); text(680,y,str(v),58,c)
  d.rounded_rectangle((100,y+90,850,y+145),24,fill='#33465a')
  if v: d.rounded_rectangle((100,y+90,100+round(750*v/t),y+145),24,fill=c)
 text(100,880,f'差：{g}件',55,'#ffd18a')
