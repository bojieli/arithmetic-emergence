from pathlib import Path
import sys,numpy as np,subprocess
q,hold=sys.argv[1:3]
tag=dict(l='weak',m='mixed',p='pure')[q]
sys.argv=['',tag,'1',sys.argv[3],'2184']
exec(Path('../../round946/impulse/high.py').read_text().split('q=subprocess')[0].replace('T+240','T+628'))
assert L==2817
_,A=profile(tag)
B=A.reshape(2,125,-1).mean(1)
assert np.max(abs(B[1]))<1e-10
b=B[0,np.minimum(np.rint(r/.02).astype(int),20000)]
b[r>400]=B[0,-1]*400/r[r>400]
if hold=='loaded':
    a=np.clip((2710-r)/160,0,1)
    b=b*a**3*(10+a*(-15+6*a))
elif hold=='stripped':b*=0
elif hold=='tail':pass
else:raise ValueError
assert np.max(abs(f[:,:,r>=155]))==0
f[0]+=b
z=np.load('../../round999/common/drive.npz')
wave=np.pad(np.stack([z['h'],z['b']]),((0,0),(0,L-2429)))
wave[:,1:]/=(2*r[1:])
assert np.max(abs(wave[:,r<155]))==0
print(q,hold,dt,'B0 Q',b[0],-400*b[400],flush=True)
out={}
for amp in [0.,1.,-1.]:
    g=f+amp*.0031655*wave[:,None,:]
    d=subprocess.check_output(['./long',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+g.tobytes())
    a=np.frombuffer(d,'d').reshape(-1,65)[:,cl]
    assert np.isfinite(a).all()
    out[str(amp)]=a
    print(q,hold,dt,amp,'max',np.max(abs(a)),flush=True)
np.savez_compressed(f'{hold}_{q}_{dt}.npz',**out)
