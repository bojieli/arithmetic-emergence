from receiver2 import calc
from pathlib import Path
import numpy as np,sys
import receiver as a
sys.path.insert(0,'../../round1140/wide')
from energy import energy
def phase(p):
    z=np.load(str(p)+'-modes.npz')['nominal']
    u=-np.unwrap(np.angle(z[:,5]+1j*z[:,6]))
    assert np.diff(u).min()>0 and np.diff(u).max()<np.pi
    return u-u[0]
def pair(rest,mov):
    return np.array([phase(Path(rest)/'rest'),phase(Path(mov)/'wide')])
def test(tag,q):
    x,y=q;s=a.s;tau=a.tau
    u=a.inverse(x,y)
    print(tag,'lab matched whole',1e6*(a.fit(y)/a.fit(x)/s-1),1e6*(a.fit(y)/a.fit(np.interp(tau,a.t,x))-1),1e6*((u[-1]-u[2000])/(6000*s)-1))
    print('windows',a.windows(u),a.windows(u,3000))
    return u
def compare():
    a.s=np.sqrt(.75);a.tau=a.s*a.t
    coarse=pair('../../round1128/width/compact','../../round1132/speed/compact')
    half=pair(*(['../../round1140/wide/compact']*2))
    medium=pair(*(['../../round1148/space/compact']*2))
    addition=medium+(half-coarse)
    p=test('forecast',addition)
    y=test('coarse',coarse);u=test('half',half);z=test('medium',medium)
    approx=z+(u-y)
    print('age forecast',a.windows(approx),a.windows(approx,3000))
    if '--verify' not in sys.argv:return
    q=pair('../pair/compact','compact')
    calc('wide',70)
    d=np.load('compact/wide.npz')
    print('discrete energy error',d['total']/energy(.5,2/3)-1)
    assert abs(d['total']/energy(.5,2/3)-1)<1e-10
    w=test('actual',q)
    for tag,r in [('from medium',z),('from half',u),('phase forecast',p),('age forecast',approx)]:
        print(tag,'worst signed change',a.windows(a.tau+w-r)[:4],'RMS ages',np.mean((w-r)[2000:]**2)**.5)
    for tag,diff in [('time',q-medium),('space',q-half),('cross',q-addition)]:
        print(tag,'RMS rest,moving phase',np.mean(diff[:,2000:]**2,axis=1)**.5)
    t=(4*q-medium)/3
    h=(81*q-16*half)/65
    both=(4*h-(81*medium-16*coarse)/65)/3
    for tag,x in [('time',t),('space',h),('both',both)]:test(tag,x)
if __name__=='__main__':compare()
