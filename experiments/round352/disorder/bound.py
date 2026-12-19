from blocks import *
from math import log1p
G={}
for line in open('patches.txt'):
 a=line.split();sub,seed,*p=map(int,a[:5]);z=complex(*map(float,a[5:]))
 G.setdefault((sub,seed),{})[tuple(p)]=z
gap=core.shape(law(core.K*xy(1,1,1)[0][0]))[1]
print('gap',gap)
print('sub seed Q V Y upper margin')
for (sub,seed),D in G.items():
 Q=sum(abs(z)**2 for z in D.values())
 pot=2*sum(abs(z)**2-4*log1p(abs(z)**2/4)for z in D.values())/Q
 c=[49/18,-1.5,.15,-1/90]
 E=6*core.K
 for i in range(3):
  for p,u in D.items():
   E+=B*sum(c[abs(j)]*(u.conjugate()*D.get(tuple(x+j*(i==k)for k,x in enumerate(p)),0)).real/Q for j in range(-3,4))
 upper=sqrt(s.Q0*E)/5-pot
 print(sub,seed,Q,pot,E,upper,gap-upper)
