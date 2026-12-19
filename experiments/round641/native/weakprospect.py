import numpy as np
from scipy.optimize import brentq
for dt in [.001,.025,.05,.1]:
 cases=[]
 for m in ['1_0.407','0_0.407','0_0.012','0_0.81374']:
  a=np.load('fine395_weak_1_'+str(dt)+'_'+m+'.npz')
  cases.append([float(a['z'].real),float(a['power'].sum())*abs(a['coeff'][2])**2])
 p=np.array(cases)
 def loss(t):return p[:,1]*np.expm1(2*p[:,0]*t)/(2*p[:,0])/11.1054
 z=brentq(lambda t:loss(t).sum()-.01,0,2e9)
 print(dt,'1pct',z,'contrib',loss(z)*100,'10M',loss(1e7).sum())
