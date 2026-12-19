import numpy as np,json
k=.20890894205034952
X=np.roll(np.eye(5),1,axis=1)
radii={}
for r in [1,2]:
 Y=np.diag(np.exp(2j*np.pi*r*np.arange(5)/5))
 lower=99
 phases=np.exp(1j*np.linspace(-np.pi/5,np.pi/5,65))
 for a in phases:
  for b in phases:
   z=a*X+b*Y
   l=np.linalg.eigvalsh(k*(4*np.eye(5)-z-z.conj().T))[0]
   lower=min(lower,float(l))
 guard=4*k*np.pi/(5*64)
 assert lower-guard>.16
 radii[r]=dict(grid=lower,correction=guard,bound=lower-guard)
print(json.dumps(radii,indent=1))
