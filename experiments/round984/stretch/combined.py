import numpy as np
from stretch984 import model,forecast,state
from aligned import traces
for delayed in [False,True]:
 for s in [1,2,3]:
  delayed_run=delayed and s<3
  model.state=traces if delayed_run else state
  model.unit.cache_clear()
  model.T=np.arange(2185 if delayed_run else 529+552*s)
  vals=[]
  for q in 'lmp':
   o,e,*_=forecast(q,(s,1.,.0625,4))
   vals.append(np.array([e+o,e-o])[:,-89:-8].mean(1))
  x=np.array(vals)
  rms=lambda z:np.mean(z*z,(0,1))**.5
  print('common end',delayed,'s',s,'signed rms',rms(x),'normalized',rms(x)/s,'gap normalized',rms(x[1:]-x[:1])/s)
