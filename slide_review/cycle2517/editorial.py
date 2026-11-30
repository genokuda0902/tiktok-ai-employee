def draw_person(d, kind):
    skin='#eab89a'; jacket='#537c9c'; ink='#142536'; light='#d8e9ed'
    d.ellipse((125,540,395,810),fill='#304c60')
    d.rounded_rectangle((165,680,350,810),40,fill=jacket)
    d.ellipse((205,555,310,680),fill=skin)
    d.pieslice((197,540,318,650),180,360,fill=ink)
    d.ellipse((271,606,279,614),fill=ink)
    d.line((270,645,291,642),fill=ink,width=3)
    end=(410,610) if kind in ('question','search','target') else (410,745)
    d.line([(320,710),(365,735),end],fill=jacket,width=35,joint='curve')
    d.ellipse((end[0]-16,end[1]-16,end[0]+16,end[1]+16),fill=skin)
    d.rounded_rectangle((125,795,395,815),8,fill=light)
