def wrap_caption(text, measure, limit):
 import re
 chunks=re.findall(r'[^、。！？\n]+[、。！？]?|[、。！？]|\n',text)
 lines=['']
 for chunk in chunks:
  if chunk=='\n':
   if lines[-1]: lines.append('')
   continue
  if measure(lines[-1]+chunk)<=limit: lines[-1]+=chunk; continue
  if lines[-1]: lines.append('')
  for c in chunk:
   if measure(lines[-1]+c)>limit and lines[-1]:
    if c in '、。！？':
     last=lines[-1][-1]; lines[-1]=lines[-1][:-1]; lines.append(last)
    else: lines.append('')
   lines[-1]+=c
 return [x for x in lines if x]
