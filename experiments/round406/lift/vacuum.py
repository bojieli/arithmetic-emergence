import numpy as np
x=np.arange(5)
U=np.roll(np.eye(5),1,axis=1)
for b in range(16):
 f=x*(1-2*((b>>np.maximum(0,x-1))%2))%5
 vals=[]
 for j in [1,2]:
  roots=[]
  for k in [-2,-1,1,2]:
   M=(np.diag(4-2*np.cos(2*np.pi*(j+k*f)/5))-U-U.T)/8
   roots.append(2*np.sqrt(np.linalg.eigvalsh(M)[0])/abs(k))
  vals.append(min(roots))
 print(b,''.join(map(str,f)),len(set(f)),*vals,min(vals))
