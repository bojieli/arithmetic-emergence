from pathlib import Path
import os,sys,subprocess,math
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageColor
from story import story
import arithmetic,physics,scaling
from math import sin,cos,pi
here=Path(__file__).resolve().parent
root=here.parents[1]
work=Path(os.environ.get('FILM_WORK','/tmp/fieldfilm'))
BG='#081123';T='#4ce9e2';G='#FFBA73';W='#EFF7F8';M='#ACC6D6';D='#254457'
FPS=24
@lru_cache(None)
def font(sz,n='Arial Bold'):return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+n+'.ttf',sz)
def txt(d,x,y,s,n,c=W,face='Arial Bold',a='mm'):
 f=font(n,face);b=d.textbbox((x,y),s,font=f,anchor=a);assert b[0]>=0 and b[2]<=1920,(s,b)
 d.text((x,y),s,fill=c,font=f,anchor=a)
def ease(x):
 z=max(0,min(1,x));return z*z*(3-2*z)
def col(a,b,u):return tuple(round(x+(y-x)*u) for x,y in zip(ImageColor.getrgb(a),ImageColor.getrgb(b)))
def circle(d,x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def grid(d,t,cx,cy,scale,collapse=0):
 nodes={}
 for i in range(5):
  for j in range(5):
   for k in range(5):
    a=t*.84-.64;u=(i-2)*cos(a)-(j-2)*sin(a);z=(i-2)*sin(a)+(j-2)*cos(a)
    h=1+.048*z
    x=cx+scale*h*u;y=cy+scale*h*((k-2)*.98+z*.39)
    x+=(cx+scale*(i-2)*1.38-x)*collapse;y+=(cy-y)*collapse
    nodes[i,j,k]=(x,y,z)
 for (i,j,k),(x,y,z) in nodes.items():
  for p in [(i+1,j,k),(i,j+1,k),(i,j,k+1)]:
   if p in nodes:d.line((x,y,*nodes[p][:2]),col('#16364A','#376575',(z+3)/6),2)
 for (i,j,k),(x,y,z) in sorted(nodes.items(),key=lambda pair:pair[1][-1]):
  e=(1+cos(2*pi*i/5-t*9))*.5
  r=(7+e*6)*(1+.11*z)
  circle(d,x,y,r+4,BG);circle(d,x,y,r,col('#27849A',G if i==2 else T,e));circle(d,x-2,y-2,r*.3,W)
def header(d,title):
 txt(d,102,86,title,70,W,a='lm');d.line((103,160,1817,160),D,3)
@lru_cache(None)
def clouds():
 data=[]
 for s in ('original','linear'):
  m=np.fromfile(here.parent/'visuals/matter'/(s+'.f64'),'<f8').reshape(81,300)
  data.append((m,m/(4*pi*np.arange(1,301)**2)))
 return data
Y,X=np.indices((500,500),dtype='f')
radius=np.sqrt((X-249.5)**2+(Y-249.5)**2)*.72
def cloud(im,d,i,t):
 mat,dens=clouds()[i];x0=515+890*i
 ts=80*min(1,t/.9);j=min(79,int(ts));f=ts-j
 row=dens[j]*(1-f)+dens[j+1]*f
 z=np.arcsinh(np.interp(radius,np.arange(1,301),row)/2e-7)/np.arcsinh(max(a.max() for _,a in clouds())/2e-7)
 a=Image.fromarray((np.clip(z,0,1)*255).astype('uint8')).convert('P')
 a.putpalette([v for k in range(256) for v in (col(BG,T if not i else G,(k/201)**.8) if k<=201 else col(T if not i else G,W,(k-201)/54))])
 cx,cy=x0,475;im.paste(a.convert('RGB'),(cx-250,cy-250),Image.fromarray((np.clip((180-radius)/24,0,1)*255).astype('uint8')))
 r=50/.72;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=W,width=2)
 txt(d,cx,218,['Interacting','Free propagation'][i],46,[T,G][i])
 energy=mat[j,:50].sum()*(1-f)+mat[j+1,:50].sum()*f
 txt(d,cx,741,f'{energy:.2f} energy units inside the circle',36)
@lru_cache(None)
def survival():
 a,b=(np.loadtxt(root/s/'gaussian_1e-05_.05.txt') for s in ['round654/formation','round661/gaussian'])
 ref=np.median(a[60:81,6])
 def avg(v,n):return v[n-1:,0]/1e6,np.convolve(v[:,6]/ref*100,np.ones(n)/n,'valid')
 x,y=avg(a,200);u,v=avg(b,20)
 return np.r_[x,u[u>10]],np.r_[y,v[u>10]]
@lru_cache(None)
def caption(line):
 im=Image.new('RGB',(1920,222),'#081123');d=ImageDraw.Draw(im)
 words=line.split();x=min(range(1,len(words)),key=lambda k:abs(len(' '.join(words[:k]))-len(' '.join(words[k:]))))
 lines=[' '.join(words[:x]),' '.join(words[x:])]
 for j,s in enumerate(lines):txt(d,960,72+65*j,s,51,W,'Arial')
 return im
def frame(i,t):
 import reveal_cycle,reveal,reveal_math,reveal_scale,reveal_matter,reveal_clock,reveal_waves
 module=next(m for cases,m in [([0,1,14],reveal),([2,3,4],reveal_math),([5,6,7],reveal_scale),([8,12],reveal_waves),([9,10],reveal_matter),([11,13],reveal_cycle)] if i in cases)
 im=module.render(i,t)
 im.paste(caption(story[i][1+(t>=.5)]),(0,858));d=ImageDraw.Draw(im)
 d.line((0,855,1920,855),D,4);d.line((0,855,1920*(i+t)/15,855),T,4)
 f=min(1,t*35,(1-t)*35)
 if f<1:im=Image.blend(Image.new('RGB',im.size,BG),im,ease(f))
 return im
def clip(i):
 p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-an','-threads','3','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-vf','scale=out_color_matrix=bt709',str(work/f'v{i:02}.mp4')],stdin=subprocess.PIPE)
 for n in range(12*FPS):p.stdin.write(frame(i,n/(12*FPS)).tobytes())
 p.stdin.close();assert p.wait()==0;print('rendered',i,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='proof':
  a=Image.new('RGB',(1440,1350))
  for i in range(15):a.paste(frame(i,.79).resize((480,270)),(480*(i%3),270*(i//3)))
  a.save(work/'proof.jpg',quality=93)
  for r in story:
   for s in r[1:]:caption(s)
 else:
  for n in sys.argv[1:]:clip(int(n))
