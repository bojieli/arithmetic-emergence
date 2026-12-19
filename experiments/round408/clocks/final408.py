# Final extrapolation table. usage: final408.py all_scores.csv [est]
import csv,sys,math
import numpy as np
from collections import defaultdict
est=sys.argv[2] if len(sys.argv)>2 else 'main'
rows=list(csv.DictReader(open(sys.argv[1])))
F=lambda r,k:float(r[k])
D=defaultdict(dict)
for r in rows:
    if int(r['s0'])!=210 or not int(r['valid']) or abs(F(r,'v')-F(r,'target'))>1.5e-4 or int(r['T'])!=420:continue
    D[(int(r['species']),F(r,'amp'),F(r,'target'))][(int(r['N']),int(F(r,'L')),round(F(r,'dt'),5))]=100*F(r,est)
def hfit(h,e,p):
    A=np.vstack([np.ones_like(h),h**p]).T;c=np.linalg.lstsq(A,e,rcond=None)[0];return c[0],c[1],float(np.sqrt(np.mean((e-A@c)**2)))
out=[]
for key in sorted(D):
    d=D[key];sp,amp,v=key
    # (1) dt correction at L=540 from 3-level cells
    dts=[]
    for N in (540,600,700,810,900):
        if all((N,540,t) in d for t in (.25,.125,.0625)):
            e0=d[(N,540,.0625)]-(d[(N,540,.125)]-d[(N,540,.0625)])/3
            dts.append(e0-d[(N,540,.25)])
    if not dts or not [N for N in (540,600,700,810,900) if (N,540,.25) in d]:continue
    ddt=np.mean(dts);ddt_sd=np.std(dts)
    Ns=[N for N in (540,600,700,810,900) if (N,540,.25) in d]
    h=np.array([540/N for N in Ns]);e=np.array([d[(N,540,.25)]+ddt for N in Ns])
    res={}
    for p in (2,4):res[p]=hfit(h,e,p)
    c0=float(np.mean(e[-2:]))   # mean of two finest: "constant" model
    # (3) box: Aitken on h=.9 series L=450,540,630 (dt=.25); compare h=1
    dL=None;dL_alt=None
    s=[d.get((500,450,.25)),d.get((600,540,.25)),d.get((700,630,.25))]
    if None not in s:
        e1,e2,e3=s;den=(e2-e1)-(e3-e2)
        a=e3-(e3-e2)**2/(-den) if abs(den)>1e-9 else e3
        a=e3+(e3-e2)**2/((e2-e1)-(e3-e2)) *(-1) if False else (e3-((e3-e2)**2)/((e3-e2)-(e2-e1)))
        dL=a-e2;dL_alt=e3-e2
    out.append((key,Ns,e,ddt,ddt_sd,res,c0,dL,dL_alt))
    print('\nspecies %d amp %.1f v %.2f  [%s]'%(sp,amp,v,est))
    print('  dt correction (dt .25 -> 0, q=2 Richardson, from %d cells): %+.4f +- %.4f pp'%(len(dts),ddt,ddt_sd))
    print('  L=540, dt->0:',' '.join('N%d:%+.3f'%(N,x) for N,x in zip(Ns,e)))
    for p in (2,4):print('  fit c + A h^%d: c=%+.4f A=%+.4f rms=%.4f'%(p,*res[p]))
    print('  mean of two finest (constant): %+.4f'%c0)
    if dL is not None:print('  box correction L=540 -> inf (Aitken on L=450,540,630 at h=.9): %+.4f ; last step L540->630: %+.4f'%(dL,dL_alt))
    cs=[res[2][0],res[4][0],c0]
    best=res[4][0]+(dL if dL is not None else 0)
    unc=math.sqrt(np.std(cs)**2+(abs(dL-dL_alt)*0.5 if dL is not None else 0.03)**2+ddt_sd**2)
    print('  ==> e_inf (h^4 fit + box) = %+.3f pp, uncertainty ~ %.3f pp (spread of h-models, box extrapolation, dt)'%(best,unc))
