from online import *
from quadfn import agefn
import subprocess
q=sys.argv[1]
zero=q=='empty'
if zero:q='l'
sys.argv=['',q,'loaded','.0625']
exec(Path('../../round1002/restore/simulate.py').read_text().split("z=np.load")[0])
if zero:f*=0
wave=drive(r)
wave[:,1:]/=(2*r[1:])
a=np.load(f'../../round1002/restore/loaded_{q}_0.0625.npz')['0.0']
for sign in ([1] if zero else [1,-1]):
    g=f+sign*E*wave[:,None]
    d=subprocess.check_output(['../../round1002/restore/long',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+g.tobytes())
    z=np.frombuffer(d,'d').reshape(-1,65)[:,cl]
    assert np.isfinite(z).all()
    H,b=sign*E*drive(np.arange(len(a)))
    r0=ref(a)
    vals=[]
    for name in ['dense','random','coherent','5']:
        ix=indices(len(a),name,1022)
        age=local(z[ix],r0)[0]
        pred=online(q,z[ix],r0)[:,0]
        assert np.max(abs(pred-np.load(f'chirp_{q}_{sign}.npz')[name][:,0]))<1e-10
        vals.append(agefn(age,pred,b[ix],H[ix],ix))
    np.save(f'quad_chirp_{q}_{sign}.npy',vals)
