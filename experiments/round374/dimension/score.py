import numpy as np
def law(r,t):
 u=t/r
 v=np.sqrt(u*u-1)
 return np.array([r*(u*v-np.arccosh(u))/(4*np.pi),(u*u-1)/(8*np.pi),u*v/(4*np.pi**2*r),(3*u*u-1)/(16*np.pi**2*r*r)])
def records():
 for species,ds in [(1,[128,160,192,240]),(2,[128,160,192])]:
  for d in ds:
   path='pairsecond/tmain' if species==2 else {192:'imagecheck/twide',240:'holdout/tholdout'}.get(d,'pairbudget/tmain')
   b,a,c=[np.loadtxt(f'{path}_{d}_{j}.dat') for j in [0,1,-1]]
   for i in [5,7,1,3]:
    x=(b[:,i+1]-b[:,i+9])/(b[:,i]+b[:,i+8])-.5*(a[:,i+1]/a[:,i]+c[:,i+1]/c[:,i])
    yield species,d,i,b[-81:,0],x[-81:]
def compare(y,M,affine=False):
 t=np.linspace(-1,1,len(y));train=t<=t[32]
 out=[]
 for m in M:
  X=np.stack([m/m[-1],np.ones(len(t)),t] if affine else [m/m[-1]],axis=1)
  w=np.linalg.lstsq(X[train],y[train],rcond=None)[0]
  out.append(np.linalg.norm((X@w-y)[~train])/np.linalg.norm(y[~train]) if w[0]>=0 else np.inf)
 return np.array(out)
if __name__=='__main__':
 for s,d,i,t,y in records():
  m=law(d,t)
  e=compare(y,m);q=compare(y,m,True)
  print(s,d,i,*np.round(e,7),np.argmin(e)+2,round(np.partition(e,1)[1]/e[1],3),*np.round(q,7))
  assert np.isclose(q[1],q[3],rtol=1e-7,atol=1e-10)
  if i==5:
   print('onset',s,d,*[np.argmin(compare(y,law(d,t-delta)))+2 for delta in [-12,-6,-3,0,3,6,12]])
