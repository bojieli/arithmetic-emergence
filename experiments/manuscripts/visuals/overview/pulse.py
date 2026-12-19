from draw import *
import draw as g
import csv
from math import sqrt
rows=list(csv.DictReader((here/'illustration.csv').open()))
def signal(r):return [{k:float(v) for k,v in z.items()} for z in rows if float(z['r'])==r]
data=[(signal(r),color,word) for r,color,word in [(1.25,T,'Stronger field'),(.8,R,'Weaker field')]]
frames=[]
for n in range(121):
 start(984,'What changes after a pulse passes?','Two simulations with opposite changes in field strength')
 t=data[0][0][n]['time']
 text(48,225,'Laboratory time',36,N,'bold','lm')
 text(967,225,str(int(t)),42,N,'bold','rm')
 for i,(series,col,title) in enumerate(data):
  y=285+i*320;row=series[n];base=y+139
  text(50,y+14,title,36,col,'bold','lm')
  text(963,y+14,'Clock position',30,gray,'normal','rm')
  def xx(z):return 50+(z+170)*914/340
  px=xx(row['path'])
  line(50,base,965,base)
  line(px,base-82,px,base+65,N,3)
  line(858,y+42,px,base-82,gray,2)
  prev=None
  for j in range(521):
   z=-170+j*340/520
   v=max(0,min(1,1-abs((sqrt(.95)*t-z-96)/32-1)))
   point=(xx(z),base-275*(row['r']-1)*v**3*(10-15*v+6*v*v))
   if prev:line(*prev,*point,col,5)
   prev=point
  dot(px,base-275*(row['background']-1),10,N)
  for k,key in enumerate(['first','second']):
   x=55+k*462
   text(x,y+263,'Clock '+str(k+1),32,gray,'normal','lm')
   gap=row[key]
   text(x+409,y+263,f'{gap:+.3f}' if abs(gap)>=.0005 else '0.000',40,col,'bold','rm')
  line(47,y+310,976,y+310)
 text(512,949,'Readings show time gained (+) or lost (−) relative to the lab.',31,N,'normal')
 if n==120:save('pulse')
 frames.append(g.im.resize((W,984),Image.Resampling.LANCZOS).quantize(96))
frames[0].save(here/'pulse.gif',save_all=True,append_images=frames[1:],duration=[650]+[60]*119+[2500],loop=0,disposal=1)
