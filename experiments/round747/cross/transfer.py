import numpy as np
d=np.genfromtxt('scores.csv',names=True,dtype=None,encoding='utf8',delimiter=',')
a=d[(d['h']==.002)&(d['bias']==0)&(d['mode']=='charged')]
for m in [False,True]:
    s=a[(a['medium']==3)==m]
    print('xy',m,'C mean',s['c'].mean(),'range',s['c'].min(),s['c'].max(),'rms c',np.mean(s['dc']**2)**.5)
base=a[(a['source']==743)&(a['medium']!=3)]
c0=np.sqrt(np.sum(base['u']**2)/np.dot(base['u'],base['b']))
print('R743 rotor c estimated from u,b',c0)
for cond in [a['source']==746,a['medium']==3]:
    s=a[cond]
    print('cross-prediction for v',s['truth'],'max b error',max(abs(s['b']-s['u']/c0**2)),'age error',max(abs(s['rate']-np.sqrt(1-(s['u']/c0)**2))))
print('all rotor scalar ages inverted',a[a['medium']!=3]['scalar'])
for j in (False,True):
 s=a[(a['medium']==3)==j]
 cphi=s['u']/np.sqrt(1-s['rate']**2)
 print('xy',j,'ages→c',cphi,'range',min(cphi),max(cphi),'vs u/b',max(abs(cphi-s['c'])))
