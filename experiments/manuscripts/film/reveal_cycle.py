from pathlib import Path
import csv
from reveal import *
base=Path(__file__).resolve().parents[2]
@lru_cache(None)
def retention(name):
 a=np.genfromtxt(base/'round1247/release'/('gauss_0.5_'+name+'.csv'),delimiter=',',names=True)
 return a['inner']/a['non'][0]
@lru_cache(None)
def stages():
 with (base/'round1244/cycle/scores.csv').open() as f:
  r={int(a['start']):float(a['peak']) for a in csv.DictReader(f) if (a['h'],a['kind'],a['b'],a['method'])==('0.25','ground','-0.02','positive')}
 return [r[i] for i in (112,224,368,480)]
def panel(im,j,t):
 x=516+j*888;col=(A,C)[j]
 d=ImageDraw.Draw(im)
 label(d,x,204,('One-way influence','Mutual influence')[j],1,col,55)
 label(d,x-212,301,'Field',1,F,43);label(d,x+212,301,'Clock',1,F,43)
 for k in range(j+1):
  y=301 if not j else 286+k*30
  a,b=(-108,108) if not k else (108,-108)
  d.line((x+a,y,x+b,y),col,4)
  u=18 if not k else -18
  d.polygon([(x+b,y),(x+b-u,y-10),(x+b-u,y+10)],fill=col)
  dot(im,x+a+(b-a)*(t*3%1),y,7,col)
 z=retention(('released','feedback')[j])
 p=min(1,max(0,(t-.065)/.69))
 v=z[round((len(z)-1)*p)]
 for l in range(100):
  angle=tau*(l+.5)/100-pi/2
  d.line((x+132*cos(angle),542+132*sin(angle),x+180*cos(angle),542+180*sin(angle)),col if l<round(100*v) else D,6)
 label(d,x,542,f'{100*v:.1f}%',1,F,74)
 label(d,x,785,'Time   '+str(round(768*p)),1,M,43)
def feedback(im,t):
 d=ImageDraw.Draw(im)
 label(d,960,80,'How much clock energy stays nearby?',1,F,74)
 d.line((960,180,960,806),D,3)
 panel(im,0,2*t)
 if t<.5:
  label(d,1404,415,'What if the clock',1,M,57)
  label(d,1404,491,'changes the field too?',1,F,57)
  label(d,1404,633,'?',1,C,135)
 else:panel(im,1,2*t-1)
def cycle(im,t):
 d=ImageDraw.Draw(im)
 label(d,960,78,'When did the clocks drift most?',1,F,75)
 label(d,960,175,'Incoming field drops by 2% and recovers',1,M,43)
 n=int(800*min(1,t/.43))
 def wave(k):
  i=min(k//200,3);u=(k-i*200)/200
  h=u**3*(10-15*u+6*u*u)
  return (160+2*k,240+77*[h,1,1-h,0][i])
 pts=[wave(i) for i in range(801)]
 d.line(pts,D,4)
 if n:d.line(pts[:n+1],C,7)
 dot(im,*wave(n),12,C)
 for i,(v,name) in enumerate(zip(stages(),['Falling','Steady','Rising','Restored'])):
  x=360+i*400
  label(d,x,382,name,ease((t-.09*i)/.06),F,46)
  q=ease((t-.32-.098*i)/.128)
  if q:
   y=731-.342*v*q
   color=C if v<=500 else A
   d.rounded_rectangle((x-110,y,x+110,732),radius=12,fill=color)
   if q>.93:label(d,x,y-41,str(round(v)),ease((q-.93)/.07),color,56)
 if t>.29:
  for a in range(160,1760,27):
   if all(abs(a+7-x)>67 for x in (360,760,1160)):
    d.line((a,560,a+14,560),M,3)
  label(d,960,799,'Peak rate error in parts per million     •     Dashed line at 500',1,M,42)
def render(i,t):
 im=sky().copy()
 (feedback if i==11 else cycle)(im,t)
 out=Image.new('RGB',(1920,1080),B);out.paste(im)
 return out
