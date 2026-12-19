import numpy as np
a=np.genfromtxt('scores.csv',delimiter=',',names=True,dtype=None,encoding='utf-8')
print('n arm stepTV agreement speed seSpeed neutralGap medianLabel worstBranch Kerror lower upper maxUpper countUnder1pct')
for n in np.unique(a['n']):
    for c in ['initial','dyadic','mixed','unbiased','diagonal']:
        x=a[(a['n']==n)&(a['arm']==c)]
        z=[x[k].mean()for k in x.dtype.names[3:-1]]
        z.insert(3,x['speed'].std(ddof=1)/np.sqrt(len(x)))
        print(n,c,*[f'{v:.7f}' for v in z],f"{max(x['upper']):.6f}",sum(x['upper']<.01))
print('largest residual',max(a['residual']))
print('min biased TV',min(a['stepTV'][np.isin(a['arm'],['initial','dyadic'])]))
for key in ['neutralGap','worstBranch','upper']:
    for c in ['initial','dyadic','diagonal']:
        print('64 mixed smaller than',c,key,np.sum(a[key][(a['n']==64)&(a['arm']=='mixed')]<a[key][(a['n']==64)&(a['arm']==c)]))
