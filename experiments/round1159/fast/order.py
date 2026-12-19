from pathlib import Path
import numpy as np,sys
from scipy.optimize import brentq
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
sys.path.insert(0,'../../round1140/wide')
sys.path.insert(0,".")
def phase(p):
    q=np.load(str(p)+'-modes.npz')['nominal']
    z=-np.unwrap(np.angle(q[:,0]+1j*q[:,1]))
    assert np.diff(z).min()>0 and np.diff(z).max()<np.pi
    return z-z[0]
def base(f,n):
    loc=['round1123/timestep','round1126/axial','round1137/spatial','round1141/space'][f*2+(n==5)]
    rf=loc if f or n==3 else 'round1123/timestep'
    return Path('../../'+rf+'/compact/rest'),Path('../../'+loc+'/compact/'+('axial' if n==3 else ("axial" if f else "axial5")))
def ratio(p):
    return (1-(2/3)**p)/((2/3)**p-.5**p) if p else np.log(1.5)/np.log(4/3)
def describe(x):
    return x.min(),x.max(),np.mean(x*x)**.5
def analyze(name,values):
    c,i,f=values
    d=(c-i)[2000:];g=(i-f)[2000:]
    k=np.dot(d,g)/np.dot(g,g)
    p=lambda k:brentq(lambda s:ratio(s)-k,-12,12) if ratio(-12)<k<ratio(12) else np.nan
    print(name,'RMS differences',describe(d)[-1],describe(g)[-1],'cos',np.dot(d,g)/np.linalg.norm(d)/np.linalg.norm(g),'norm order',p(np.linalg.norm(d)/np.linalg.norm(g)),'projected order',p(k))
    print(name,'RMS deviations from p4 and p2 normalized to coarse-medium',*[np.linalg.norm(d-ratio(j)*g)/np.linalg.norm(d) for j in [4,2]])
def test(n):
    a.s=np.sqrt(1-(n/10)**2);a.tau=a.s*a.t
    key='axial' if n==3 else 'wide'
    print('speed',n/10)
    cases=[base(0,n),(Path('../space/compact/rest'),Path('compact/'+key)),base(1,n)]
    history=[];phases=[]
    for r,z in cases:
        if not Path(str(z)+'-modes.npz').exists() or not Path(str(r)+'-modes.npz').exists():print('pending',r,z);continue
        x,q=phase(r),phase(z)
        age=a.inverse(x,q)
        print(r,z,'lab matched whole',1e6*(a.fit(q)/a.fit(x)/a.s-1),1e6*(a.fit(q)/a.fit(np.interp(a.tau,a.t,x))-1),1e6*((age[-1]-age[2000])/(a.tau[-1]-a.tau[2000])-1))
        print('windows 1000 3000',a.windows(age),a.windows(age,3000))
        if history:print('change since previous',a.windows(a.tau+(history[-1]-age))[:4])
        phases.append((x,q));history.append(age)
    if len(history)==3:
        analyze('rest phase',[x for x,q in phases])
        analyze('moving phase',[q for x,q in phases])
        analyze('age',history)
        c,i,f=history
        print('RMS and order of ≥1000 intervals')
        N=int(np.ceil(1000/a.s))
        A=B=C=0.
        for j in range(2000,8001-N):
            def inc(d):
                return (d[j+N:]-d[j])/(a.tau[j+N:]-a.tau[j])
            d,g=inc(c-i),inc(i-f)
            A+=d@d;B+=d@g;C+=g@g
        R=(A/C)**.5
        print('ratio,cosine,order',R,B/(A*C)**.5,brentq(lambda s:ratio(s)-R,-12,12))
        for p in [2,4]:
            extrap=f+(f-i)/((4/3)**p-1)
            print('sensitivity extrapolation',p,a.windows(extrap)[:4])
if __name__=='__main__':
    for n in [5]:
        test(n)
        a.comparison(Path('../space/compact/rest'),Path('compact/wide'))
