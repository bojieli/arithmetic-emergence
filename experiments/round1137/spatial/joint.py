"""Conditional extrapolations. No mixed term estimated from the L-shaped sample."""
from score import *
from pathlib import Path
third=Path('../../round1135/confirm/compact')
a0=read(Path('../../round1114/transfer/compact'))
a1=read(base)
b=read(Path('compact'))
a2=np.stack([wave(third/x)['phase'] for x in ('static','axial')])
for name in ('static','axial'):
 x=wave(third/name)
 assert np.allclose(x['params'],[8000,1,.025,(.3 if name=='axial' else 0),1])
def extrapolate(a0,a1,a2,b):
 time12=(4*a2-a1)/3
 time01=(4*a1-a0)/3
 time012=(16*time12-time01)/15
 return {f'{key}_p{p}':T+2**p/(2**p-1)*(b-a1) for p in [2,4] for key,T in [('t01',time01),('t12',time12),('t012',time012)]}
phase=extrapolate(a0,a1,a2,b)
age=extrapolate(*[inverse(*q) for q in (a0,a1,a2,b)])
ref=inverse(*phase['t12_p4'])
for name,v in phase.items():
 y=measure(name,v)[0]
 print(name,'direct age v phase discrepancy',windows(tau+y-age[name])[:4])
 print(name,'vs ref',windows(tau+y-ref)[:4])
for lam in [-1,-.1,0,.1,1]:
 # vary the unobserved mixed term so the h=1 -> .5 shift vanishes,
 # increases or changes sign as dt shrinks. Multiplicative variation
 # is illustrative and has no statistical interpretation.
 v=phase['t12_p4']+lam*16/15*(b-a1)
 y=measure('mixed '+str(lam),v)[0]
 print('change vs ref',windows(tau+y-ref)[:4])
