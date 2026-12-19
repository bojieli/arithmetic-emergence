import numpy as np
d=np.genfromtxt('scores.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
for s in ['drift','full','stress','quiet','noise','large']:
 for g in [d['case']<14,d['case']>=14,np.ones(len(d),bool)]:
    a=d[g&(d['setting']==s)]
    print(s,a['case'].min(),a['case'].max(),len(a),'scale',np.nanmax(a['scale_error']),'minDen',np.nanmin(a['min_den']))
    for k in ['curve','count','raw','wrong','frac']:
        x=np.abs(a[k]);print(k,'pass',sum(x<=.01),'invalid',sum(~np.isfinite(x)),'max',np.nanmax(x),'median',np.nanmedian(x))
