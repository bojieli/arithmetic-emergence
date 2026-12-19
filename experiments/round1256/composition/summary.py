import numpy as np
from pathlib import Path
def load(tag,name):
 return np.genfromtxt(Path(tag,name+'.csv'),delimiter=',',names=True,dtype=None,encoding='utf8')
for profile in ['21','12']:
 ph=load(profile,'phase')
 tests=load(profile,'checks')
 for h in [1,.5]:
    p=ph[(ph['h']==h)&(ph['method']=='positive')]
    q=ph[(ph['h']==h)&(ph['method']=='raw')&(ph['m']=='a')]
    if len(p)==0:continue
    print(profile,h,'forward amp, turns',p['amp'].min(),p['minstep'].min(),p['maxstep'].max(),'raw failures',q['first'])
    r=tests[tests['h']==h]
    print('energy',min(r['launch']),min(r['current']),max(r['drift']))
 s=load(profile,'scores')
 print('ratio h lag  odd32(3) oddRMS ordinary ratio360/lag  full(P,N ppm) late(P,N ppm) full_age(P,N) pair_age(P,N) terminal(P,N) raw(P,N ppm)')
 for h in [1,.5]:
    z=s[s['h']==h]
    if not len(z):continue
    def odd(lag):return z[(z['lag']==lag)&(z['method']=='positive')&(z['start']==1200)&(z['sign']=='odd')]
    for lag in (0,360,720):
        o=odd(lag)
        def pick(start,key='peak',ids=[0,1,2],method='positive'):
            r=z[(z['method']==method)&(z['start']==start)&(z['lag']==lag)&np.isin(z['mode'],ids)]
            if len(r)==0:return 'invalid'
            return tuple(round(float(max(abs(r[key][r['sign']==tag]))),5) for tag in ('pos','neg'))
        print(profile,h,lag,np.round(o['peak32'],2),round(o['rms'][0],6),round(odd(360)['rms'][0]/o['rms'][0],5),pick(0),pick(1200),pick(0,'age',[0,1]),pick(0,'age',[2]),pick(0,'final',[0,1]),pick(0,method='raw'))
