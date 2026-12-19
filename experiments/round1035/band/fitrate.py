import sys
sys.path.insert(0,'../../round1022/online')
from model import *
from scipy.integrate import cumulative_trapezoid as integ
def features(y,x):
 return np.column_stack([regressors(y,x,3),x[:,np.triu_indices(6)[0]]*x[:,np.triu_indices(6)[1]]])
def record(a,z,b,ix):
 y,x=local(z[ix],ref(a))
 Z=features(y,x)
 H=integ(Z,y,initial=0,axis=0)
 refage=np.arange(len(b))+integ(b,initial=0)
 return y,H,y-refage[ix]
def data():
 for k,q in enumerate('lmp'):
  for i,(key,a,p,m) in enumerate(train(q)):
   b=target(key,np.arange(len(a)))
   for sign,z in [(1,p),(-1,m)]:
    for sched in ['dense','random']:
     ix=indices(len(a),sched,120+i+31*k)
     y,H,t=record(a,z,sign*b,ix)
     # Fit integrated local rate error over all prefix lengths
     h=np.column_stack([H,t])
     yield k,group(key),h.T@h/len(h)
def choose():
 q,g,M=map(np.array,zip(*data()))
 rows=[]
 for n in [54,75]:
  ids=np.r_[np.arange(n),-1]
  A=M[:,ids][:,:,ids]
  for spec in [0,1]:
   for lam in [1e-8,1e-6,1e-4,.01]:
    def coeff(k,fold):
     return fit(A[(g!=fold)&((q==k)if spec else True)].mean(0),lam)
    e=0
    for k in range(3):
     for fold in range(4):
      v=np.r_[coeff(k,fold),-1.]
      e+=v@A[(q==k)&(g==fold)].sum(0)@v
    rows.append(((e/len(A))**.5,n,spec,lam,np.array([coeff(k,-1) for k in range(3)])))
 print('uncorrected',M[:,-1,-1].mean()**.5)
 for row in sorted(rows):print(row[:4])
 np.save('coef.npy',min(rows)[-1])
if __name__=='__main__':choose()
