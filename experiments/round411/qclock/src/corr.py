import numpy as np, glob, sys, warnings
warnings.filterwarnings('ignore')
# Protocol step: if the clock's core charge changed, the reference tick is w_rest(N_core), not w_rest(N_0).
# Build w(N) from the family table and apply d ln w / d ln N locally.
fam=[]
for fn in sorted(glob.glob('sol*.npz')):
    d=np.load(fn); fam.append((float(d['N']),float(d['w'])))
fam.sort(); N=np.array([f[0] for f in fam]); W=np.array([f[1] for f in fam])
def dlnw_dlnN(n0):
    i=int(np.clip(np.searchsorted(N,n0)-1,0,len(N)-2))
    return (W[i+1]-W[i])/(N[i+1]-N[i])*n0/np.interp(n0,N,W)
print('# d ln w / d ln N at N(b=1.0)=%.4f : %.5f ;  at N(b=1.2)=%.4f : %.5f'%(38.39578,dlnw_dlnN(38.39578),44.47707,dlnw_dlnN(44.47707)))
print('%-44s %8s %11s %11s %11s'%('run','v','dN_core/N','dev raw','dev corrected'))
for fn in sys.argv[1:]:
    f=open(fn);hd=f.readline();f.close();d=np.loadtxt(fn)
    w=float(hd.split(' w=')[1].split()[0]);N0=float(hd.split(' N=')[1].split()[0])
    t=d[:,0];m=(t>=float(sys.argv[0]) if False else (t>=250)&(t<=400))
    if m.sum()<5: continue
    tc=t[m]-t[m].mean()
    v=np.polyfit(tc,d[m,2],1)[0]; g=1/np.sqrt(1-v*v)
    ph=np.unwrap(np.angle(d[:,14]+1j*d[:,15])); tick=-np.polyfit(tc,ph[m],1)[0]
    dN=d[m,7].mean()/d[0,7]-1
    wref=w*(1+dlnw_dlnN(N0)*dN)
    print('%-44s %8.5f %11.2e %11.2e %11.2e'%(fn.split('/')[-1][:-4],v,dN,tick*g/w-1,tick*g/wref-1))
