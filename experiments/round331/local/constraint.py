import sys,inspect,os
os.environ['STENCIL']='mixed'
sys.path.insert(0,'../../round316/stencil')
import stencil,experiment as E,lattice as L,law
from itertools import product
from math import sin
exec(inspect.getsource(E.run).replace('s=(r+1)%3','s=0'),E.__dict__)
def den(n,r,p):
 a=L.freq(n,r,p[1:]);x=.8*a/n
 return L.den(n,r,p)*x/sin(x) if x else L.den(n,r,p)
def vertex(n,r,p,q,sym=1):
 assert r==0
 G=L.metric(n,L.plus(p,q,-1)[1:])
 a,d,v,w=law.raw(n,L.ang(n,p),L.ang(n,q),2 if sym!=2 else 0)
 b=w*(den(n,r,p)+den(n,r,q))/4 if sym else 0
 return L.mtx(lambda i,j:a[i][j]/(G[i]*G[j])-b*L.eta[i][j])
E.F=vertex
E.den=den
for n in (4,8,16,32,64,128):
 for pol in (-1,0,1):
  for i,vs in enumerate(E.geometries[:2]):
   for j,sig in enumerate(product((-1,1),repeat=3+(pol<0))):
    gap,err,rows=E.run(n,0,vs,sig,pol)
    for row in rows:print(n,pol,i,j,gap,*row)
