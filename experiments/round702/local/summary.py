import numpy as np
d=np.genfromtxt('scores.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
for mode in np.unique(d['mode']):
 for noise in (0.,1.e-8):
    print('mode',mode,'noise',noise)
    for name,cond in [('control',d['case']<14),('new same',(d['case']>=14)&(d['mixed']==0)),('new mixed',(d['case']>=14)&(d['mixed']==1))]:
        for r in (1,0):
            a=d[(d['mode']==mode)&(d['noise']==noise)&cond&((d['exchange']==1) if r else True)]
            print(name,r,len(a),*[f'{key} {sum(abs(a[key])<.01)}/{len(a)} max {np.nanmax(abs(a[key])):.6f}'for key in ['envelope','raw','count','frac']], 'invalid',sum(~np.isfinite(a['envelope'])),'reversals',sum(a['reversal']>0))
