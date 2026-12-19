import numpy as np
from collections import Counter
d=np.genfromtxt('scores.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
for m,h,ratio in [(0,.004,.25),(0,.004,.5),(0,.008,.25),(0,.008,.5),(0,.016,.5),(1,.008,.5),(2,.004,.25)]:
 print('medium,h,dt/h',m,h,ratio)
 for mode in ('centroid','gates','follow','gates_raw','follow_raw'):
    a=d[(d['medium']==m)&(d['h']==h)&(d['dt_h']==ratio)&(d['winding']>0)&(d['mode']==mode)]
    n=a[(a['status']=='ok')]
    print(mode,Counter(a['status']),'passed',sum((abs(n['dv'])<.005)&(abs(n['dr'])<.005)),*[f"{k} {max(abs(n[k])):.8f}" for k in ['dv','dr','dratio','geom_error','speed_vs_centroid','rate_vs_centroid']] if len(n) else [])
    if m==0 and h==.004 and ratio==.25 and mode in ('gates','follow','centroid'):
        for r in [0.8,1.6]:
            z=a[a['winding']==r]
            print(mode,r,'given',*[round(u,8) for k in ['speed','rate','rest_ratio','finite_ratio','diagnostic']for u in z[k]],'pair mismatch',np.ptp(z['rest_ratio']),'vs',np.ptp(z['finite_ratio']))
