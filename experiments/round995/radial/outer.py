from pathlib import Path
import sys
exec(Path('../../round983/energy/charge.py').read_text().split('q=subprocess')[0].replace('T=1150','T=1600'))
name=sys.argv[4]
if name=='trim':
 a=np.clip((64-r*c)/16,0,1)
 f*=a**3*(10+a*(-15+6*a))
if name in ["r400","r800"]:
 _,A=profile(tag)
 B=A.reshape(2,125,-1).mean(1)
 assert np.max(abs(B[1]))<1e-10
 b=B[0,np.minimum(np.rint(r/.02).astype(int),20000)]
 b[r>400]=B[0,-1]*400/r[r>400]
 # taper only outside the core's past domain for T≤1600
 a=np.clip((int(name[1:])-r)/100,0,1)
 f[0]+=b*a**3*(10+a*(-15+6*a))

q=subprocess.check_output(['./surface',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+f.tobytes()+np.bincount(cl).astype('i').tobytes())
z=np.frombuffer(q,'d').reshape(-1,4,15,8)
assert np.isfinite(z).all() and len(z)==4000
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
X=f[:,cl]
F,T=X
Fr=CubicSpline(r,F,axis=-1)(r,1)
a=F*(2+F)
M=(4*a-a[data('tour')[0][:,1:]].sum(axis=1))/8
e=(.5*T**2+a*M/8).mean(0)
e[:Fr.shape[1]]+=.5*np.mean(Fr**2,0)
E=simpson(e*r*r,x=r)
np.savez_compressed(f'surf{name}_{tag}_{h}_{dt}.npz',E=E,q=simpson(np.concatenate([np.zeros_like(z[:1]),z]),dx=.4,axis=0)/E*1.e6)
