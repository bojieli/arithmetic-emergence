from design import *
from scipy.interpolate import CubicSpline
import csv
maps=np.load('maps.npz')
roots={999:Path('../../round999/common'),1008:Path('../../round1008/joint')}
tags=dict(l='weak',m='mixed',p='pure')
def rec(family,q,hold,dt):
    root=roots[family]
    if family==999 and hold=='stripped':file=root/f'states_1_{tags[q]}_1.0_{dt}.npz'
    else:
        if family==999:root=Path('../../round1002/restore')
        file=root/f'{hold}_{q}_{dt}.npz'
    z=np.load(file)
    return z['0.0'],z['1.0'],z['-1.0']
def proj(y):
    z=y.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
    return np.unwrap(np.angle(z@z[0].conj()))
def emit(y,inv,H):
    age=inv(proj(y))
    # Index i holds the estimate for delayed frame i+D, issued on frame i+2D
    v=np.array([np.convolve(age,h,mode='valid')for h in H])
    assert np.allclose(v[0],age[D:-D],rtol=0,atol=1e-10)
    return v
def one(family,q,hold,dt):
    H=maps[q];a,p,m=rec(family,q,hold,dt)
    t=np.arange(len(a));inv=CubicSpline(proj(a),t)
    out=np.array([emit(s,inv,H)for s in [p,m]])
    assert np.max(abs(emit(a,inv,H)-t[D:-D]))<1.e-8
    assert np.max(abs(out[0,:,:1000]-emit(p[:1300],inv,H)))<1.e-9
    mindiff=np.diff(out,axis=2).min((0,2))
    out=(out-t[D:-D])*1e6
    # held-out nominal point-clock age, evaluator only
    drive=np.load(roots[family]/'drive.npz')['h'][:len(t)]*3165.5
    ideal=drive[D:-D]
    # Cost even for ideal point-clock input
    ideal_out=np.stack([np.convolve(drive,h,mode='valid')for h in H])
    err=out-np.array([1,-1])[:,None,None]*ideal
    rows=[]
    for lo,hi in [(1946,2026),(1800,1900),(155,1795),(1945,2034)]:
        ix=slice(lo-D,hi-D+1)
        r=err[:,:,ix]
        assert r.shape[2]==hi-lo+1
        odd=(r[0]-r[1])/2;even=(r[0]+r[1])/2
        cost=ideal_out[:,ix]-ideal[ix]
        rms=lambda z:np.sqrt((z*z).mean(-1))
        for k,name in enumerate(methods):
            rows.append((family,q,hold,dt,lo,name,odd[k].mean(),even[k].mean(),r[0,k].mean(),r[1,k].mean(),rms(odd)[k],rms(even)[k],rms(cost)[k],mindiff[k]))
    return rows
if __name__=='__main__':
 rows=[]
 print('columns',methods)
 for family,dt in [(1008,.0625),(999,.0625),(1008,.04)]:
  for hold in ['loaded','stripped']:
   R=[]
   for q in ('lp' if family==1008 else 'lmp'):
    rr=one(family,q,hold,dt)
    R.extend(rr);rows.extend(rr)
    if dt==.0625:
        print(family,q,hold,'mean odd even',np.array([r[6:8]for r in rr[:6]]).T.round(2))
   for lo in [1946,1800,155,1945]:
    X=np.array([r[6:]for r in R if r[4]==lo]).reshape(-1,len(methods),8)
    rms=lambda z:np.sqrt(np.mean(z*z,axis=0))
    o,e,_,_,ro,re,c,_=rms(X).T
    print(family,hold,dt,lo,'RMS odd, signed mean, odd frames, signed frames, ideal cost, min slope')
    print(np.stack([o,np.hypot(o,e),ro,np.hypot(ro,re),c,np.min(X[:,:,7],0)]).round(3))
 with open('scores.csv','w')as f:
    w=csv.writer(f);w.writerow('family clock hold dt lo method odd even pos neg frameodd frameeven idealcost minslope'.split());w.writerows(rows)
