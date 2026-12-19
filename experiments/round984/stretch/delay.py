from pathlib import Path
import numpy as np,sys,subprocess
tag=sys.argv[1]
src=Path('../../round946/impulse/high.py').read_text().split('q=subprocess')[0]
exec(src)
count=int(sys.argv[5])
q=subprocess.check_output(['./delayed',str(L),str(h),str(dt),str(T),str(count),sys.argv[6],sys.argv[7]],input=idx.astype('i').tobytes()+f.tobytes())
out=np.frombuffer(q,'d').reshape(T+1,-1)
a,p,y=out[:,:-1].reshape(T+1,3,65)[:,:,cl].transpose(1,0,2)
p=p+out[:, -1:]
assert np.isfinite(y).all()
np.savez_compressed(f'd{sys.argv[6]}_fields_{tag}_{h}_{dt}_{count}.npz',a=a,p=p,y=y)
