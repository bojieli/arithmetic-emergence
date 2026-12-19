from online import *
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
    if zero:np.save('empty.npy',z[:,0])
    else:np.savez_compressed(f'chirp_{q}_{sign}.npz',**sets(q,a,z,1022))
