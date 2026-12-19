import numpy as np
def load(path):
    return np.genfromtxt(path+'.csv',names=True,dtype=None,encoding='utf8',delimiter=',')
d=load('shift');p=load('paths');r=load('feedback')
assert len(d)==96 and set(d['status'])=={'ok'}
for mode in ('centroid','follow','gates'):
 print('mode',mode)
 for a in (.001,.003,.01,.03):
    y=d[(d['amp']==a)&(d['mode']==mode)&(d['h']==.004)&(d['m']==0)]
    z=d[(d['amp']==a)&(d['mode']==mode)&(d['h']==.004)&(d['m']==2)]
    print(a,'shift',y['delta'],'matched residual',y['rematched_resid'],'uniform',z['rematched_resid'],'max Δresid',max(abs(y['rematched_resid']-z['rematched_resid'])))
print('rematch nonfinite',sum(~np.isfinite(d['rematched_resid'])))
for amp in [.003,.01,.03]:
 for h in [.008,.004]:
    s=p[(p['amp']==amp)&(p['m']==0)&(p['h']==h)&(p['frame']=='whole')]
    print('path',amp,h,s['path'],s['moving_same_path'],s['rest_shift'],s['weakpath_delta'])
for k in (1,2):
 print('feedback',k)
 for dt in (.032,.016,.008):
    a=r[(r['dt']==dt)&(r['k']==k)&(r['amp']==.03)]
    print(dt,'model [2,3,1,0]',a['shift'],'amp=.03 R732 uniform',a['measured_shift'][0])
 for amp in [.003,.01,.03]:
    a=r[(r['dt']==.032)&(r['k']==k)&(r['amp']==amp)]
    print('amplitude',amp,'scalar−full',a['shift'][0]-a['shift'][3],'perturb−full',a['shift'][1]-a['shift'][3])
