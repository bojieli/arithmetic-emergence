import numpy as np
# Full Bloch cell assembled from twisted step permutations. Spatial phase per site.
X,Y,W,Z=np.indices((5,)*4).reshape(4,-1)
def step(x,y,w,z):return np.eye(625)[np.ravel_multi_index((x%5,y%5,w%5,z%5),(5,)*4)]
steps=[step(X+1,Y,W,Z),step(X,Y+1,W,Z+X),step(X,Y,W+1,Z)]
js=np.array([1,-4,6,-9,11,-14,16])
coef=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
for axis in [(1,0,0),(1,2,3)]:
 for k in [.1,.03,.01,.003,.001]:
  p=k*np.array(axis)/np.linalg.norm(axis)
  z=2-2*np.cos(5*p)
  G=np.sum(z/25+z*z/300)
  U=sum((coef@np.exp(1j*js*t))*u for u,t in zip(steps,p))
  m=np.linalg.eigvalsh((6*np.eye(625)-U-U.conj().T)/8)
  for a in [1,.1,.01,0]:
   poles=k*k/(G+a*a*m)
   print(''.join(map(str,axis)),k,a,poles[0],poles[1],sum(poles>.5),flush=True)
   if k==.001 and a==1:assert poles[1]<8e-6 and abs(poles[0]-1)<1e-7
   if not a:assert sum(poles>.5)==625
