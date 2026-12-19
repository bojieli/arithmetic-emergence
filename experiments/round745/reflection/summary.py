import numpy as np
d=np.genfromtxt('scores.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
u=.5337;c=.712768189823743;rho=np.sqrt(1-(u/c)**2)
print('expected',u,rho,u/c**2)
for m in (0,2):
 for h in [.016,.008,.004,.002]:
    s=d[(d['medium']==m)&(d['h']==h)&(d['bias']==0)]
    for mode in ['charged','joint','scalar','phase','envelope']:
        if h!=.002 and mode!='charged':continue
        a=s[s['mode']==mode]
        print(m,h,mode,*(f'{k}={v:.7f},{w:.7f}' for k,(v,w) in [('v',a['speed']),('skew',a['skew']),('age',a['rate']),('scalar',a['scalar_rate']),('age_all',a['rate_full']),('skew_pred_age',np.sqrt(1-a['skew']*a['speed']))]),'max error',max(abs(a['speed']-u)),max(abs(a['rate']-rho)))
    ss=d[(d['medium']==m)&(d['h']==h)&(d['mode']=='charged')]
    print('seed sensitivity',max(np.ptp(ss[ss['k']==k]['speed']) for k in (1,2)))
