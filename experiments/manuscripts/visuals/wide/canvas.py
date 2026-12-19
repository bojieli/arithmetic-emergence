"""Native 1440 by 810 data graphics for the article."""
from pathlib import Path
import sys,math,csv,json
from math import sin,cos,pi,tau
import numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
VIS=HERE.parent
ROOT=VIS.parents[1]
sys.path.insert(0,str(VIS/'story'))
import kit as g
from kit import BG,C,A,R,W,V,D,M,shade,txt,line,circle,path,poly,arrow,rect,orb,glow
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
def start(n,topic,title,note):
 g.S=2
 g.im=Image.new('RGB',(2880,1620),BG);g.d=ImageDraw.Draw(g.im)
 line(62,50,112,50,C,6)
 txt(132,50,topic.upper(),27,C,True,'lm')
 txt(1378,50,f'{int(n+(n>5)+(n>24)):02}   /   27',26,M,False,'rm')
 txt(60,124,title,54,W,True,'lm',1325)
 line(62,720,1378,720,D,2)
 txt(62,765,note,32,M,False,'lm',1316)
def label(x,y,t,c=W,s=34,anchor='lm',b=True):txt(x,y,t,s,c,b,anchor)
def frame():return g.im.resize((1440,810),Image.Resampling.LANCZOS)
def save(k):frame().save(HERE/(k+'.png'));print(k,flush=True)
def animate(k,draw,n=45,ms=105):
 fs=[]
 for j in range(n):
  draw(j/(n-1))
  fs.append(frame().quantize(128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE))
 save(k)
 fs[0].save(HERE/(k+'.gif'),save_all=True,append_images=fs[1:],loop=0,duration=[750]+[ms]*(n-2)+[2700],optimize=False,disposal=1)
def dashed(x,y,u,v,col=M,w=3):
 for t in np.arange(0,1,.032):
  q=min(t+.018,1)
  line(x+t*(u-x),y+t*(v-y),x+q*(u-x),y+q*(v-y),col,w)
def axes(xlim,ylim,xt,yt,title,box=(174,246,1305,618),lx=False,ly=False,sz=30):
 l,t,r,b=box
 def tr(z,q,p,lo):
  f=np.log10 if lo else np.asarray
  return p[0]+(f(z)-f(q[0]))/(f(q[1])-f(q[0]))*(p[1]-p[0])
 X=lambda x:tr(x,xlim,(l,r),lx)
 Y=lambda y:tr(y,ylim,(b,t),ly)
 label(l,195,title,M,31)
 for v in yt:
  a,s=v if isinstance(v,tuple) else (v,str(v))
  line(l,Y(a),r,Y(a),D,2);label(l-24,Y(a),s,M,sz,'rm',False)
 for v in xt:
  a,s=v if isinstance(v,tuple) else (v,str(v))
  line(X(a),b,X(a),b+10,M,2);label(X(a),b+42,s,W,sz,'mm')
 return X,Y
def trace(X,Y,x,y,c=C,mark=True,w=6):
 pp=list(zip(X(x),Y(y)));path(pp,c,w)
 if mark:
  for a,b in pp:circle(a,b,10,BG,c,5)
def legend(x,y,c,t,sz=30):
 line(x,y,x+48,y,c,6);label(x+65,y,t,c,sz)
def run(fs):
 for f in fs:
  if len(sys.argv)==1 or f.__name__ in sys.argv[1:]:f()
