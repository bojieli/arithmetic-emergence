from rerun import *
import math,cmath
from functools import cache
from collections import Counter
delta=math.tau/5
roots=[cmath.exp(-1j*delta*i) for i in range(5)]
@cache
def win(d,R):
 m=abs(int(5*d*R))
 return [(j,roots[j%5],math.cos(math.pi*j/(2*m))**16 if R>0 else 1.) for j in range(-m,m)]
def observe(v,d,c,R):
 w=win(d,R)
 n=len(v)//4
 V=A=B=I=0j;M=0
 for j,k,h in w:
  ix=4*((c+j)%n)
  f=h*complex(v[ix+2],v[ix+3])
  A+=f;B+=f*k;V+=v[ix]*h*k
  m=v[ix+1]*h
  M+=m;I+=m*k
 A*=.005/d;B*=.005/d;V*=.01/d;I*=.01/d;M*=.2/d
 def dec(z):return round(cmath.phase(z*z)/delta)*3%5
 def read(z,t=1e-12):
  if abs(z)>t and min(abs(A),abs(B))>1e-6:return dec(z*A*B.conjugate())
 return [read(V),read(V,1e-10),read(20*I/M) if M>=1e-6 else None,read(I),dec(V) if abs(V)>1e-12 else None], [abs(A),abs(B),abs(V),abs(I),M],I*roots[c%5]
def frames():
 for name,jobs,fn in [('old',tasks(),root/'self.bin'),('new',cases(),Path('distance.bin'))]:
  x=array('d',fn.read_bytes());ix=0
  if sys.byteorder!='little':x.byteswap()
  for tag,d,q,a,b,spin,law,g,L,ca,amp,pil,ps,bs,ox,mode,alpha,beta,cp in jobs:
   n=d*5*L
   target=q*a*b%5 if min(a,b)>=0 and g else None
   for t in [0,2.4,4.8,6.4] if name=='old' else times(tag):
    p=x[ix];v=x[ix+1:ix+4*n+1];ix+=1+4*n
    yield dict(tag=tag,d=d,q=q,a=a,b=b,t=t,target=target,g=g,peak=p),v,n//2+ox
  assert ix==len(x)
def reads():
 archived={(j[-1],j[2],j[3],t):complex(z,w) for j,r in json.load(open('../../round136/distance/distance.json')) if j[0]==8 and j[7]==80 for t,z,w,*_ in r}
 err=[];centers=[]
 for m,v,c in frames():
  d=m['d'];tag=m['tag'];n=len(v)//4
  center=max(range(n),key=lambda x:v[4*x+1])
  local=max(range(c-10*d,c+10*d+1),key=lambda x:v[4*(x%n)+1])
  if m['t']==6.4 and tag in ['raw','large','relative']:centers.append([tag,(center-c)/(5*d),center==local])
  for place,index in [('fixed',c),('minus',c-5*d),('plus',c+5*d),('remote',c+35*d),('crest',center),('local',local),('global',0),('origin',n//2)]:
   for R in ([2] if place=='local' else [-n/(10*d)] if place=='global' else [4] if place=='origin' else [.5,1,2,4,8,16,-4] if place=='fixed' else [1,2,4,8]):
    dec,mag,I=observe(v,d,index,R)
    if place=='global' and tag in [9,15] and m['g']:err.append(abs(I-archived[tag,m['a'],m['b'],m['t']]))
    yield dict(**m,p=place,R=R,dec=dec,mag=mag)
 print('distance comparisons',len(err),max(err))
 print('crest displacement',min(r[1] for r in centers),max(r[1] for r in centers),sum(r[2] for r in centers),len(centers))
if __name__=='__main__':
 rows=list(reads())
 print('peak',max(r['peak'] for r in rows))
 Path('results.json').write_text(json.dumps(rows,separators=(',',':'),allow_nan=False))
