import math,cmath,json
from pathlib import Path
from bound import terms,F
from math import pi,cos,log
def certify():
 K=500;bands=list(terms(K))
 mx=max(abs(z[1]) for z in bands)
 tail=F(4,K+1)
 worst=0
 for L in range(5,mx+4):
  def bound(j):
   x=sum(abs(a) for k,w,r,s,a in bands if k>1 and w%L in (j,L-j))+tail+F(2,1000)
   assert x<F(1,2)
   return x+x**3/(6*(1-x*x))
  b=2*bound(1)+bound(2)
  assert b<F(628,1000)
  if b>worst:worst=b;at=L
 return dict(maxband=mx,last=mx+3,worst=float(worst),length=at)
def trial(L,a,b,mode,e=.25):
 # Single y and single x. Input phase applied by the path itself.
 def path(X,Z):
  ops=[(1,0)]*a+[(0,1)]*b+[(-1,0)]*a+[(0,-1)]*b
  if mode=='reverse':ops=[(0,1)]*b+[(1,0)]*a+[(0,-1)]*b+[(-1,0)]*a
  for dx,dy in ops:
   Z=(Z+dy*X*(mode!='flat'))%5;X=(X+dx)%10
  return Z
 def u(x,w,z):
  j=path(x,z)
  k=j if mode=='both' else z
  return e*((mode!='delete1')*cos(2*pi*((4*w+j*L)%(5*L))/(5*L))+(mode!='delete2')*cos(2*pi*((3*w+2*k*L)%(5*L))/(5*L)))
 def update(x,w,z):
  v=u(x,w,z)
  s=sum(u(x+dx,w+dw,z+dy*x*(mode!='flat')) for dx,dy,dw in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
  return 1.72*v-v+.04*s+.004*v*log(max(1e-100,v*v))
 return [[update(4,w,z) for z in range(5)] for w in range(5*L)]
def test(L,mode):
 rs=[]
 for a in range(5):
  for b in range(5):
   field=trial(L,a,b,mode)
   p=None if mode.startswith('delete') else 0 if mode in ['flat','both'] else (a*b*(-1 if mode=='reverse' else 1))%5
   for prec in ([None,6,5,4,3] if mode=='normal' else [None]):
    u=[math.fsum(row if prec==None else (round(x,prec) for x in row))/5 for row in field]
    miss=blank=0;minmag=100;maxerr=0
    for s in range(5*L):
     seg=(u+u)[s:s+L]
     z,t=(2*sum(v*cmath.exp(-2j*pi*k*j/L) for j,v in enumerate(seg))/L for k in (1,2))
     value=cmath.phase(z*z*t.conjugate())
     mag=min(abs(z),abs(t))
     pred=None if mag<1.e-4 else round(value*5/(2*pi))*2%5
     miss+=pred!=p;blank+=pred is None
     if p!=None:maxerr=max(maxerr,abs(cmath.phase(cmath.exp(1j*(value-6*pi*p/5)))))
     minmag=min(minmag,mag)
    rs.append(dict(a=a,b=b,precision=prec,truth=p,miss=miss,blank=blank,maxerr=maxerr,minmag=minmag))
 return dict(L=L,mode=mode,trials=rs)
if __name__=='__main__':
 proof=certify()
 print(proof,flush=True)
 out=[test(l,'normal') for l in [5,9,10,12,13,15,19,23,28,32]]
 out+=[test(l,k) for l in [5,19] for k in ['reverse','flat','both','delete1','delete2']]
 for prec in [None,6,5,4,3]:
  r=[z for d in out if d['mode']=='normal' for z in d['trials'] if z['precision']==prec]
  print(prec,sum(v['miss'] for v in r),max(v['maxerr'] for v in r),min(v['minmag'] for v in r))
 for d in out[10:]:print(d['L'],d['mode'],sum(v['miss'] for v in d['trials']))
 Path('bare.json').write_text(json.dumps(dict(proof=proof,records=out),indent=1))
