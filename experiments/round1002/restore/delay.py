from pathlib import Path
import sys,numpy as np,subprocess
q=sys.argv[1];hold=sys.argv[2]
sys.argv=['',q,hold,'.0625']
exec(Path('simulate.py').read_text().split('z=np.load')[0])
for delay in [0,551,1104]:
    out=subprocess.check_output(['./delayed',str(L),'1','.0625','2184','1','1',str(delay)],input=idx.astype('i').tobytes()+f.tobytes())
    z=np.frombuffer(out,'d').reshape(T+1,-1)
    a,p,_=z[:,:-1].reshape(T+1,3,65)[:,:,cl].transpose(1,0,2)
    p=p+z[:,-1:]
    assert np.max(abs(a-np.load(hold+'_'+q+'_0.0625.npz')['0.0']))<1e-8
    np.save('shift_'+hold+'_'+q+'_'+str(delay)+'.npy',p)
    print(q,delay,flush=True)
