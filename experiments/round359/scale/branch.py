from radial import solve
from math import pi
print('S g beta RMS physical_E flux_fraction sink_over_beta rel_virial iters')
for S in [1,4*pi]:
 for g in [1,.5,.25,.125]:
  B=g**8/S**6
  q=[solve(B**(1/6),5,h,-12,11) for h in [.02,.01,.005]]
  a=q[-1]
  for z in q:
   assert abs(z['flux']+z['sink']-1)<1e-8
   assert z['E']<0 and 0<z['sink']<5*B/96
  assert abs(a['Q']/a['K']-4)<.0001
  assert abs(a['E']/q[-2]['E']-1)<1e-4
  print(S,g,B,a['rms']*S/g**2,a['E']*g**4/S**2,a['flux'],a['sink']/B,abs(a['Q']/a['K']-4),a['steps'])
