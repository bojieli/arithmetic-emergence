import numpy as np,itertools
x=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
for a in range(1,5):
 vals=[]
 for tail in itertools.product(range(5),repeat=4):
  f=np.array((0,)+tail)
  gaps=[]
  for j in range(5):
   M=(np.diag(4-2*np.cos(2*np.pi*(j+a*f)/5))-U-U.T)/8
   gaps.append(np.sqrt(max(0,np.linalg.eigvalsh(M)[0])))
  vals.append((min(gaps),''.join(map(str,f))))
 top=max(vals)[0]
 print(a,top,[f for g,f in vals if abs(g-top)<1e-10],max(g for g,f in vals if abs(g-top)>1e-10))
