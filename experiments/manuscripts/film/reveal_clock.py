import math,numpy as np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from physics import clocks
W='#f3f8ff';D='#304768';C='#4ce9e2';A='#ffb54f';M='#b4c8e4';BG='#081123'
@lru_cache(None)
def font(n):return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n)
@lru_cache(None)
def records():return clocks()
def render(i,t):
 im=Image.new('RGB',(1920,1080),BG);d=ImageDraw.Draw(im)
 def txt(x,y,s,n,col=W):d.text((x,y),s,font=font(n),fill=col,anchor='mm')
 p,ph,peaks=records();u=min(1,t*1.7)
 x=np.interp(u*72,np.arange(73),p)
 X=260+1400*(x-p[0])/(p[-1]-p[0])
 txt(960,88,'Two clocks on the same route',69)
 for j,c in enumerate([C,A]):
  y=295+316*j
  d.line((140,y,1780,y),D,5)
  for k in range(21):d.line((260+k*70,y-11,260+k*70,y+11),D,4)
  z=np.interp(u*72,np.arange(73),ph[j])
  if X>410:
   pts=[(v,y-54*math.cos(np.interp((v-260)/1400*72,np.arange(73),ph[j]))) for v in range(260,int(X-115),2)]
   d.line(pts,c,7)
  d.ellipse((X-115,y-115,X+115,y+115),BG,c,6)
  for l in range(12):
   a=l*math.pi/6
   d.line((X+95*math.sin(a),y-95*math.cos(a),X+108*math.sin(a),y-108*math.cos(a)),c,4)
  d.line((X,y,X+82*math.sin(z),y-82*math.cos(z)),c,9);d.ellipse((X-12,y-12,X+12,y+12),fill=W)
 if t>.56:
  d.rounded_rectangle((372,193,1390,704),35,fill='#10213a',outline=D,width=3)
  txt(881,279,'Largest gap at half wave speed',48)
  txt(881,432,f'{peaks[0]:.0f}',174,C)
  txt(881,568,'parts per million',65)
  txt(881,649,'After calibration at rest',40,M)
 txt(960,790,'Prepared motion in two separate simulations',42,M)
 return im
