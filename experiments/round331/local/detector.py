import os,sys
os.environ['STENCIL']='mixed'
sys.path.insert(0,'../../round317/orient')
import orient,law
from orient import *
def tensor(n,r,p,q,sym):
 k=plus(p,q,-1)
 M=stencil.metric(n,k[1:])
 a,d,v,w=law.raw(n,ang(n,p),ang(n,q),enabled)
 return mtx(lambda i,j:a[i][j]/(M[i]*M[j]))
def denominator(n,r,p):
 a=freq(n,r,p[1:]);H=.8/n
 return den(n,r,p)*H*a/sin(H*a)
orient.F=tensor
orient.den=denominator
dirs.append((mul((11,10,2),1/15),mul((-10,10,5),1/15),mul((2,-5,14),1/15)))
dirs.extend([(lawD,lawA,lawB) for lawD,lawA,lawB in [(mul((1,2,-2),1/3),mul((-2,2,1),1/3),mul((2,1,2),1/3)),(mul((20,12,9),1/25),mul((-15,16,12),1/25),mul((0,-15,20),1/25))]])
for i in range(5):
 d,a,b=dirs[i]
 assert abs(dot(a,b))+abs(dot(d,a))+abs(dot(d,b))<1e-12
 for n in (8,16,32,64,128):
  for enabled in (0,1,2,3):
   v,y,z,gap,_=measure(n,i,10,20)
   print(i,n,enabled,abs(v/predict(0)-1),abs(y),abs(z),gap,flush=True)
