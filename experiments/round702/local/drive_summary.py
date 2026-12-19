import numpy as np
d=np.genfromtxt('local.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
for regime in ('local','reference'):
 for noise in [0,1e-8]:
    for m in [0,1]:
        for n in [0,1]:
            a=d[(d['mode']==regime)&(d['noise']==noise)&(d['mixed']==m)&((d['case']>=22)==n)]
            print(regime,noise,'mixed',m,'new',n,*[f'{key} {sum(abs(a[key])<.01)}/{len(a)} max {np.nanmax(abs(a[key])):.6f}'for key in ['envelope','raw','count','frac']], 'invalid',sum(~np.isfinite(a['envelope'])),'reversals',sum(a['reversal']>0))
