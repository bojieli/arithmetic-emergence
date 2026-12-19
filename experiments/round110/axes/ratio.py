import proof,clocks,json,math
from pathlib import Path
from clocks import gamma,temporal,spatial,paired
from proof import coeff,all_j,at0,atmax,span,lift
# Lower bound numerator of d(log(R2/R1))/ds after clearing R1 R2.
R=proof.I(at0['R'].a,atmax['R'].b)
delta=(coeff[1]['gap']*all_j['Rp']*R-coeff[0]['gap']*all_j['Rp']*R)
assert delta.a>0
def certified(r,d):
 return proof.check(3*coeff[r-1]['gap']/d)['R']
def ratio(d):return certified(2,d)/certified(1,d)
angles=[ratio(d) for d in [2,3,4]]
def margin(a,b):
 # (1+epsilon)^2 b < (1-epsilon)^2 a
 def gap(x):return (1-x)*(1-x)*a-(1+x)*(1+x)*b
 lo,hi=0,100000
 while hi>lo+1:
  m=(hi+lo)//2
  if gap(lift(m)/10**9).a>0:lo=m
  else:hi=m
 L=lo
 lo,hi=0,100000
 while hi>lo+1:
  m=(hi+lo)//2
  if gap(lift(m)/10**9).b<0:hi=m
  else:lo=m
 return (L,hi)
bounds=[margin(a,b) for a,b in zip(angles,angles[1:])]
print('derivative numerator',delta,'ratio',angles,'thresholds ppb',bounds)
assert min(v[0] for v in bounds)>10000
def predicted(d):
 def R(r):
  a,_,b=temporal(3*spatial(r,0,'x')[0]/d)
  return -b/(gamma*a)
 return R(2)/R(1)
def observe(r,d,scale,split):
 lam=spatial(r,0,'x')[0]*(1 if split else 3/d)
 phi=.01*scale
 # Fractional modulation measured with independent parity-mixing transfer.
 return (paired(lam,-phi,gamma)-paired(lam,phi,gamma))/(2*paired(lam,0,gamma))
rows=[]
bank={d:predicted(d) for d in range(2,13)}
for d,split in [(d,False) for d in bank]+[(4,True)]:
 for scale in (.17,1.,2.2):
  z=observe(2,d,scale,split)/observe(1,d,scale,split)
  guess=min(bank,key=lambda j:abs(z-bank[j]))
  rows.append(dict(d=d,split=split,scale=scale,ratio=z,guess=guess,error=abs(z-bank[guess])))
print('correct',sum(row['d']==row['guess'] for row in rows),max(r['error'] for r in rows),[row['guess'] for row in rows if row['split']])
Path('ratio.json').write_text(json.dumps(dict(scale=proof.D,derivative_numerator=delta,ratio_enclosures=angles,
 thresholds_ppb=bounds,bank=bank,observations=rows),default=lambda x:[x.a,x.b],indent=2)+'\n')
