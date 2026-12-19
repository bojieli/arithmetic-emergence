from concurrent.futures import ThreadPoolExecutor
from scipy.special import roots_legendre,eval_legendre
import numpy as np,subprocess,sys
from pathlib import Path
g=np.sqrt(1.25)
amplitudes={1174:(1+1/g)/2,1182:1.,1187:1/np.sqrt(g),1185:1.}
def run(args):
 P,K,r=args
 key=f'{r}-{K}-{2*(P-1)}.npz'
 if Path(key).is_file():return
 L=2*(P-1)
 x,w=roots_legendre(2*L+1);x=x[L:];w=w[L:];w[0]*=.5
 n=np.arange(0,L+1,2)
 H=eval_legendre(n[:,None],x)
 G=H*w*(2*n[:,None]+1)
 np.testing.assert_allclose(G@H.T,np.eye(P),atol=1.e-13)
 probe=eval_legendre(n,0.)
 blob=b''.join(np.asarray(d,dtype='<f8').tobytes() for d in (H,G,x,probe))
 p=subprocess.run(['./limit',str(P),str(K),str(amplitudes[r]),str(1 if r==1185 else g)],input=blob,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 y=np.frombuffer(p.stdout,dtype=float).reshape(8001,5)
 z=np.frombuffer(p.stderr,dtype=float).reshape(3,P,5,210)
 assert np.isfinite(y).all() and np.isfinite(z).all()
 v=np.exp(-2j*K*np.pi*np.arange(5)/5)/5
 q=y@v;radial=np.einsum('alji,j->ali',z,v)
 np.savez_compressed(key,q=q,radial=radial)
 print(key,'min amp,step',min(abs(q[2000:]))/abs(q[0]),min(np.angle(q[:-1]/q[1:])),flush=True)
if __name__=='__main__':
 todo=[(P,K,r) for P in [6,7] for r in [1182,1187,1174,1185] for K in [1,2] if (r!=1185 and (K==2 or (K==1 and r==1174 and P==4)))]
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,todo))
