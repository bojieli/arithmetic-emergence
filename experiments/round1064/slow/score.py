import numpy as np
from itertools import combinations
curves=[];predictions=[]
rms=lambda x:np.mean(x*x,0)**.5
for q,name in zip(['l','m','p','414'],['W','M','P','414']):
 f=np.load('../../round1052/adiabatic/future_'+name+'_11520.npz')
 z=[np.load(f'{q}_11520_{s}.npz') for s in [1,-1]]
 assert abs(np.trapezoid(z[0]['b'])-.35611875)<1e-10
 a,b=[x['e']*1e6 for x in z]
 assert a.shape==f['odd'].shape
 for k,u in [('odd',(a-b)/2),('even',(a+b)/2)]:
  t=slice(380,11901)
  print(q,k,'measured',rms(u[t]),'pred',rms(f[k][t]),'error',rms(u[t]-f[k][t]),'pass',rms(u[t]-f[k][t])[1]<10,'late',u[12109:12190].mean(0))
 curves.append(np.concatenate([a[t],b[t]]))
 predictions.append(np.concatenate([(f['even']+s*f['odd'])[t] for s in [1,-1]]))
for z in [curves,predictions]:print('pairs',rms(np.concatenate([a-b for a,b in combinations(z,2)])))
