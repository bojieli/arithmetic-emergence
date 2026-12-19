# Extrapolation of eps(h,dt,L) -> (0,0,inf). usage: fit408.py scores.csv
import csv,sys,math
import numpy as np
from collections import defaultdict
from scipy.optimize import curve_fit
rows=list(csv.DictReader(open(sys.argv[1])))
F=lambda r,k:float(r[k])
def table(est,s0=210):
    D=defaultdict(dict)
    for r in rows:
        if int(r['s0'])!=s0 or not int(r['valid']) or abs(F(r,'v')-F(r,'target'))>1.5e-4:continue
        key=(int(r['species']),F(r,'amp'),F(r,'target'),int(r['T']))
        D[key][(int(r['N']),int(F(r,'L')),round(F(r,'dt'),5))]=100*F(r,est)   # percentage points
    return D
def dt_corrected(d,N,L):
    """return (e at dt->0, flag) using q=2 Richardson from the two finest available dt"""
    dts=sorted([dt for (n,l,dt) in d if n==N and l==L])
    if len(dts)<2:return None
    a,b=dts[0],dts[1]            # a finer
    ea,eb=d[(N,L,a)],d[(N,L,b)]
    q2=ea-(eb-ea)*a**2/(b**2-a**2)
    return q2,len(dts)
def hfit(pts,p):
    h=np.array([x for x,_ in pts]);e=np.array([y for _,y in pts])
    A=np.vstack([np.ones_like(h),h**p]).T
    c,res,_,_=np.linalg.lstsq(A,e,rcond=None)
    r=e-A@c;return c[0],c[1],float(np.sqrt(np.mean(r**2)))
def freefit(pts):
    h=np.array([x for x,_ in pts]);e=np.array([y for _,y in pts])
    try:
        po,_=curve_fit(lambda h,c,A,p:c+A*h**p,h,e,p0=[e[-1],e[0]-e[-1],3],maxfev=20000)
        return po
    except Exception:return None
def run(est='main',s0=210,T=420):
    D=table(est,s0)
    out=[]
    for key in sorted(D):
        if key[3]!=T:continue
        d=D[key];sp,amp,v,_=key
        pts=[]
        for (N,L) in sorted({(n,l) for (n,l,dt) in d if l==540}):
            r=dt_corrected(d,N,L)
            if r:pts.append((540/N,r[0],r[1],N))
        if len(pts)<3:continue
        pts.sort()
        hp=[(h,e) for h,e,_,_ in pts]
        print('\nspecies %d amp %.1f v %.2f  [%s, window start %d]  L=540, dt->0 (q=2 Richardson)'%(sp,amp,v,est,s0))
        for h,e,nd,N in pts:print('   N%-4d h=%.3f  eps(dt->0)=%+.4f pp  (from %d dt levels)'%(N,h,e,nd))
        for p in (2,4):
            c,A,rms=hfit(hp,p);print('   fit c + A h^%d : c=%+.4f  A=%+.4f  rms=%.4f'%(p,c,A,rms))
        c,A,rms=hfit([(0,0)]+[(0,0)][:0] if False else hp,0) if False else (np.mean([e for _,e in hp]),0,np.std([e for _,e in hp]))
        print('   constant model : c=%+.4f rms=%.4f'%(c,rms))
        po=freefit(hp)
        if po is not None and len(hp)>=4:print('   free exponent: c=%+.4f A=%+.4f p=%.2f'%tuple(po))
        # L dependence
        for hl in (0.9,1.0):
            lp=sorted([(L,e) for (N,L,dt),e in d.items() if abs(L/N-hl)<1e-6 and dt==0.25])
            if len(lp)>=3:print('   L-scan h=%.1f dt=.25:'%hl,' '.join('L%d:%+.3f'%(L,e) for L,e in lp))
if __name__=='__main__':
    run(sys.argv[2] if len(sys.argv)>2 else 'main')
