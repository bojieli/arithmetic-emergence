from pathlib import Path
from math import sin,cos,acos,sqrt,pi,tau
from cmath import exp
from collections import defaultdict
import random,csv
rng=random.Random(133)
K0=.20890894205034987;r=.41524542946407314;eta=r+.04*(12*(1+K0)+.2);a=1+eta;b=1+1/eta
with open('identity.txt','w')as out:
 print('epsilon cases max_on_shell_residual max_coefficient_40_error max_coefficient_36_error min_predicted_norm',file=out)
 for e in [1,.25]:
  K=K0*e*e;H=1+K0-K
  def P(u,z):
   l=u+4*K*sin(z/2)**2+4*H*sin(5*z/2)**2
   x,y=a-.04*l,b-.04*l
   return 1+.5*((x*y)**2-(x+y)**2)
  A=.5*(.04*H)**4;B=4*K/H*A
  err=0;e40=e36=0;lo=2
  for _ in range(120):
   x,y=[8*(1+K0)*rng.random() for __ in range(2)]
   k,z,t=[tau*rng.random() for __ in range(3)]
   U,V=P(x,z),P(y,k-z)
   for sign in [-1,1]:
    th=acos(U)+sign*acos(V)
    err=max(err,abs(U**2+V**2-2*cos(th)*U*V-sin(th)**2))
   def F(z):
    u,v=P(x,z),P(y,k-z)
    return u**2+v**2-2*cos(t)*u*v-sin(t)**2
   values=[F(tau*i/128) for i in range(128)]
   def D(j):return sum(v*exp(-1j*tau*i*j/128)for i,v in enumerate(values))/128
   p40=2*A*A*exp(-20j*k)*(cos(20*k)-cos(t))
   p36=4*A*B*exp(-18j*k)*(cos(18*k)-cos(t)*cos(2*k))
   e40=max(e40,abs(D(40)-p40));e36=max(e36,abs(D(36)-p36));lo=min(lo,max(abs(p40),abs(p36)))
  print(e,120,err,e40,e36,lo,file=out)
  assert max(e40,e36,err)<1e-13
with open('lattice.txt') as f:
 rows=[{k:float(v) for k,v in x.items()}for x in csv.DictReader(f,delimiter=' ')]
with open('summary.txt','w')as out:
 print('L epsilon target normalized_phase_count_all neutral_TT charged_TT neutral_unfolded neutral_folded neutral_diff exact_count',file=out)
 by=defaultdict(list)
 for v in rows:by[int(v['L']),v['epsilon'],int(v['target'])].append(v)
 for k,group in by.items():
  def W(kind,channel=None):
   return sum(x['plus']+x['cross'] for x in group if int(x['character']>0)==kind and x['channel']!=3 and (channel==None or x['channel']==channel))
  print(*k,sum(x['count_norm']for x in group),W(0),W(1),*[W(0,j)for j in range(3)],int(sum(x['exact_count'] for x in group)),file=out)
