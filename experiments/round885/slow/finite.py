from pathlib import Path
import sys
sign=float(sys.argv.pop(1))
exec(Path('run.py').read_text().split("chunk='raw=")[0])
raw=subprocess.check_output(['./gauge',str(L),*map(str,[h,dt,T,sign,margin,s])],input=idx.astype('i').tobytes()+f.tobytes())
Z=np.frombuffer(raw,'d').reshape(T+1,65)[:,cl]
a=Z.reshape(T+1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
ref=a[0]/np.linalg.norm(a[0])
phase=np.r_[0,np.cumsum(np.angle(np.sum(a[:-1].conj()*a[1:],1)))]
np.savez_compressed(f'finite/{tag}_{s}_{h}_{dt}_{T}_{sign}.npz',z=a@ref.conj(),r=np.linalg.norm(a,axis=1),phase=phase)
print(tag,s,h,dt,T,sign,'phase',phase[-1],flush=True)
