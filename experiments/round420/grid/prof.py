# Compare the radial profile <u^2>(r) measured around the density peak of a grid run (PR lines)
# with round412's stationary profiles, matched on the central value.  Background-free in the core.
import sys, re, glob, numpy as np
def branch(d):
    out=[]
    for fn in sorted(glob.glob('/public-tools/grid420/prof_d%d_*.txt'%d)):
        a=np.loadtxt(fn)
        if a.ndim<2 or a.shape[1]<11: continue
        r=a[:,0]; u2=(a[:,6:11]**2).mean(1)
        out.append((fn.split('/')[-1],r,u2))
    return out
for fn in sys.argv[1:]:
    d=3; last=None; drb=1.0
    for ln in open(fn):
        if ln.startswith('# grid.cu'):
            d=int(re.search(r' d=(\d+)',ln).group(1))
        m=re.search(r' drb=([0-9.]+)',ln)
        if m: drb=float(m.group(1))
        if ln.startswith('PR '): last=ln
    if last is None: print('no PR in',fn); continue
    f=last.split('|')[0].split(); t=float(f[1]); v=np.array([float(x) for x in f[2:]])
    r=(np.arange(len(v))+0.5)*drb
    bg=np.median(v[-8:])
    print('## %s d=%d t=%.1f  peak <u^2>=%.5g  far(background) <u^2>=%.4g'%(fn,d,t,v[0],bg))
    bs=branch(d)
    if not bs: continue
    k=int(np.argmin([abs(np.log((b[2][0]+1e-30)/(v[0]+1e-30))) for b in bs]))
    nm,rb,u2b=bs[k]
    print('#  matched branch profile: %s  (central <u^2>=%.5g)'%(nm,u2b[0]))
    print('#  %6s %12s %12s %8s'%('r','grid','branch','ratio'))
    for rr in np.arange(0,min(r[-1],60),4.0)+0.5*drb:
        g=np.interp(rr,r,v); b=np.interp(rr,rb,u2b)
        print('   %6.2f %12.5g %12.5g %8.3f'%(rr,g,b,g/b if b>0 else np.nan))
