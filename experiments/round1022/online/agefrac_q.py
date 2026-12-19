from online import *
from quadfn import agefn
import subprocess
q,hold=sys.argv[1:3]
sys.argv=['',q,hold,'.0625']
exec(Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0])
root=Path('../../round1008/joint')
z=np.load(root/'drive.npz')
wave=np.pad(np.stack([z['h'],z['b']]),((0,0),(0,L-2429)))
wave[:,1:]/=(2*r[1:])
a=np.load(root/f'{hold}_{q}_0.0625.npz')['0.0']
from run import features,phase
for sign in [0,1,-1]:
    g=f+sign*E*wave[:,None]
    d=subprocess.check_output(['./fine',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+g.tobytes())
    x=np.frombuffer(d,'d').reshape(-1,65)
    if sign==0:
        standard=ref(x[:,cl])
        standard[1][:,0]/=16
        continue
    vals={n:[]for n in [0.,1.e-6,1.e-5,1.e-4]}
    for seed in range(10):
        rng=np.random.default_rng(380+seed)
        u=np.r_[0,np.cumsum(rng.integers(8,89,1000))]
        u=u[u<len(x)]
        t=u/16
        y=x[u][:,cl]

        from extras import remap
        target=sign*E*remap(z['b'][:,None],t).ravel()
        H=sign*E*remap(z["h"][:,None],t).ravel()
        for n in vals:
            obs=y+rng.normal(size=y.shape)*n
            v=online(q,obs,standard)
            age=local(obs,standard)[0]
            err=abs(v[:,0]-target)/E*100
            vals[n].append(agefn(age,v[:,0],target,H,t))
    np.save(f'quad_{hold}_{q}_{sign}.npy',np.stack(list(vals.values())))
