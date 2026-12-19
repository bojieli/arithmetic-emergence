import numpy as np
d=np.genfromtxt('extra.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
for s in ['drift','noise','large','xlarge']:
 for g in [d['case']<18,d['case']>=18,np.ones(len(d),bool)]:
    a=d[g&(d['setting']==s)]
    x=np.abs(a['curve'])
    print(s,a['case'].min(),a['case'].max(),len(a),'pass',sum(x<=.01),'invalid',sum(~np.isfinite(x)),'max',np.nanmax(x),'median',np.nanmedian(x),'max fraction error',np.nanmax(abs(a['frac'])))
