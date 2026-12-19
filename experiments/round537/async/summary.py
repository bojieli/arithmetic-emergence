import numpy as np
x=np.genfromtxt('rows.csv',names=True,delimiter=',',dtype=None,encoding=None)
for k in ['mixed','wave']:
 for s in [0,1e-5,1e-4]:
    d=x[(x['kind']==k)&(x['dt']==.00625)&(x['step']==.05)&(x['factor']==1)&(x['skew']==0)&(x['sigma']==s)]
    e=abs(d['fit']-d['truth'])
    print(k,s,len(e),'heldout medians',np.median(d['initial']),np.median(d['final']),'offset RMS',(e@e/len(e))**.5,'cond',np.median(d['smax']/d['smin']))
