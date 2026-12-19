from config import *
from array import array
from math import log,pi,isfinite
import cmath
co=[[cmath.exp(-2j*pi*j*k/5) for k in range(5)] for j in (1,2)]
e=1+.04*(-.8+.2*log(84.79318771573914))
def optimize(u,v):
 # min max |u_i-r*v_i| over 0≤r≤1
 pairs=[((a if b>=0 else -a),abs(b)) for a,b in zip(u,v)]
 mid=0.;left=0.;right=max(map(abs,u))
 ratio=0.
 for j in range(52):
  mid=(left+right)*.5
  lo,hi=0.,1.
  for a,b in pairs:
   if b==0:
    if abs(a)>mid:lo=2.;break
   else:lo=max(lo,(a-mid)/b);hi=min(hi,(a+mid)/b)
   if lo>hi:break
  if lo<=hi:right=mid;ratio=.5*(lo+hi)
  else:left=mid
 assert abs(max(abs(a-ratio*b) for a,b in pairs)-right)<1.e-11
 return right,ratio
def measure(A,B):
 x,y=A;X,Y=B
 d0=max(abs(a-b) for a,b in zip(x,X));d8=max(abs(a-b) for a,b in zip(y,Y))
 gap,ratio,side=min((*optimize(y,Y),0),(*optimize(Y,y),1))
 return dict(origin=d0,offset=d8,both=max(d0,d8),unknown=max(d0,.5*gap),ratio=ratio,larger=side)
def study(d):
 n=160*d+1
 raw=array('d');raw.frombytes(Path(str(d)+'.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 assert len(raw)==10*n*len(list(plan())) and all(isfinite(z) for z in raw)
 logrows=[s.split()[1:] for s in Path(str(d)+'.log').read_text().splitlines() if s.startswith('start ')]
 assert logrows==[[k,f'{amp:.4f}',str(nl),str(j)] for k,amp,nl,j,p in plan()]
 traces={};imag=0.;err=0.
 for m,(tag,a,nl,j,p) in enumerate(plan()):
  i=tags.index(tag);T=[]
  for offset in range(2):
   y=[]
   for r,c0 in enumerate(co):
    for t in range(n):
     k=10*(m*n+t)+5*offset
     v=sum(z*h for z,h in zip(raw[k:k+5],c0))/a
     imag=max(imag,abs(v.imag))
     if not nl:err=max(err,abs(v-D[str(d)][j][i][offset][r][t]))
     y.append(v.real/(e if t%4 in (1,2) else 1))
   T.append(y)
  traces[j,i,a if nl else 0.]=T
 print('d',d,'linear error',err,'imaginary',imag,flush=True)
 assert err<1e-7
 out=dict(error=err,imaginary=imag,profiles=[])
 for j in range(3):
  g={}
  for val in [0.,.001,.01,.1]:
   for how in (['linear'] if val==0 else ['positive','negative','paired']):
    def get(i):
     x=traces[j,i,val];y=traces[j,i,-val]
     if how=='paired':return [[(a+b)/2 for a,b in zip(X,Y)] for X,Y in zip(x,y)]
     return y if how=='negative' else x
    g[f'{how}/{val}']=measure(get(0),get(1))
  print(j,'linear',g['linear/0.0'],'min',min(q['unknown'] for q in g.values()),flush=True)
  out['profiles'].append(g)
 Path(str(d)+'.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for d in sys.argv[1:] or (1,2,4,8,16):study(int(d))
