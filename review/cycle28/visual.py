from PIL import Image, ImageDraw

def chart(im, values, labels):
    if len(values)!=len(labels) or not values or min(values)<0 or max(values)<=0: raise ValueError('invalid chart data')
    d=ImageDraw.Draw(im); scale=max(values); colors=['#56c9ef','#77e8d1'];
    for i,v in enumerate(values):
        y=875+i*105
        d.rounded_rectangle((105,y,900,y+60),radius=20,fill='#253c54')
        if v: d.rounded_rectangle((105,y,105+round(795*v/scale),y+60),radius=20,fill=colors[i%2])
    return im
