"""Shared drawing tools for the article's explainer series."""
import math
from PIL import Image, ImageDraw, ImageFont,ImageColor,ImageChops
from pathlib import Path
from functools import lru_cache
import numpy as np
S=2
BG='#081123'; W='#f3f8ff'; M='#b4c8e4'; D='#304768'; C='#4ce9e2'; A='#ffb54f'; R='#ff7187'; V='#bc9bff'
folder=Path(__file__).resolve().parent
def clamp(t):return max(0.,min(1.,t))
def ease(t):
 u=clamp(t);return u*u*(3-2*u)
@lru_cache(None)
def rgb(c):return ImageColor.getrgb(c)
def shade(c1,c2,t):return '#%02x%02x%02x'%tuple(round(a+(b-a)*clamp(t)) for a,b in zip(rgb(c1),rgb(c2)))
@lru_cache(None)
def font(s,b=True):
 return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',int(s*S))
def txt(x,y,s,size=38,color=W,bold=True,anchor='mm',maxw=None):
 s=str(s);f=font(size,bold)
 if maxw:
  m=max(f.getlength(l) for l in s.split('\n'))/S
  if m>maxw:f=font(math.floor(size*maxw/m),bold)
 d.multiline_text((x*S,y*S),s,fill=color,font=f,anchor=anchor,align={'l':'left','m':'center','r':'right'}[anchor[0]],spacing=6*S)
def line(x,y,u,v,color=D,width=3):d.line((x*S,y*S,u*S,v*S),fill=color,width=max(1,round(width*S)))
def path(points,color=W,width=4):d.line([(x*S,y*S) for x,y in points],fill=color,width=max(1,round(width*S)),joint='curve')
def circle(x,y,r,fill=None,stroke=None,width=3):d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=fill,outline=stroke,width=max(1,round(width*S)))
def rect(x1,y1,x2,y2,fill=None,stroke=None,width=3,r=16):d.rounded_rectangle((x1*S,y1*S,x2*S,y2*S),radius=r*S,fill=fill,outline=stroke,width=max(1,round(width*S)))
def poly(points,fill):d.polygon([(x*S,y*S) for x,y in points],fill=fill)
def arrow(x,y,u,v,color=W,width=5,head=16):
 a=math.atan2(v-y,u-x);c=head*math.cos(a);s=head*math.sin(a)
 line(x,y,u-c*.65,v-s*.65,color,width)
 poly([(u,v),(u-c-s*.59,v-s+c*.59),(u-c+s*.59,v-s-c*.59)],color)
@lru_cache(250)
def light(n,col,strength):
 m=min(n,150);a=np.linspace(-1.,1.,2*m,dtype='f')
 I=np.maximum(1-np.hypot(a[:,None],a),0)**2
 return Image.fromarray(np.clip(I[:,:,None]*np.array(rgb(col),dtype='f')*strength,0,255).astype('uint8'))
def glow(x,y,r,color=C,strength=.4):
 n=round(r*S)
 if n<1:return
 z=light(n,color,round(strength,3))
 if z.width!=2*n:z=z.resize((2*n,2*n),Image.Resampling.BILINEAR)
 p=(round(x*S)-n,round(y*S)-n)
 im.paste(ImageChops.add(im.crop((*p,p[0]+2*n,p[1]+2*n)),z),p)
@lru_cache(160)
def ball(n,col):
 a=np.linspace(-1,1,2*n,dtype='f');x,y=a[None,:],a[:,None];rr=x*x+y*y;z=np.sqrt(np.maximum(0,1-rr))
 L=.18+.73*np.maximum(0,-.39*x-.51*y+.75*z)+.52*(1-z)**3
 sh=.8*np.exp(-((x+.33)**2+(y+.44)**2)*13)
 p=np.clip(L[:,:,None]*np.array(rgb(col),dtype='f')+255*sh[:,:,None],0,255).astype('uint8')
 return Image.fromarray(p),Image.fromarray(np.uint8(rr<=1)*255)
def orb(x,y,r,color=C):
 glow(x,y,r*2.15,color,.46)
 n=max(1,round(S*r));a,b=ball(n,color);im.paste(a,(round(x*S)-n,round(y*S)-n),b)
@lru_cache(1)
def bg():
 a=np.linspace(-1,1,480,dtype='f');val=np.exp(-2*(a[:,None]**2+a[None,:]**2))
 return Image.fromarray(np.uint8(np.array(rgb(BG))+val[:,:,None]*[9,18,32])).resize((960*S,960*S))
def start(title):
 global im,d
 im=bg().copy();d=ImageDraw.Draw(im)
 txt(480,92,title,54,W,maxw=890)
def end(s,color=W):
 line(48,794,912,794,D,2)
 txt(480,865,s,40,color,maxw=884)
def frame():return im.resize((960,960),Image.Resampling.LANCZOS)
def save(stem):
 f=folder/(stem+'.png');frame().save(f);print(f.name,f.stat().st_size,flush=True)
def animate(stem,draw,n=80,ms=90,hold=2400):
 frames=[]
 for i in range(n):
  draw(i/(n-1))
  z=frame()
  if i==0:
   import PIL.ImagePalette
   pal=z.quantize(196,method=Image.Quantize.MEDIANCUT).getpalette()[:588]
   for color in [C,A,W,M,D,V,R,BG]:
    for t in [.18,.35,.52,.72,.9,1]:pal.extend(rgb(shade(BG,color,t)))
   ref=Image.new('P',(1,1));ref.putpalette(pal)
  frames.append(z.quantize(palette=ref,dither=Image.Dither.NONE))
 save(stem)
 f=folder/(stem+'.gif')
 frames[0].save(f,save_all=True,append_images=frames[1:],duration=[ms+350]+[ms]*(n-2)+[hold],loop=0,optimize=False,disposal=1)
 print(f.name,f.stat().st_size,flush=True)
