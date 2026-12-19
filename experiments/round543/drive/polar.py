from basis import *
from scipy.interpolate import CubicSpline
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from cal import predict
import subprocess,time,sys
def run(arg):
 i,k,m,h,dt=arg
 w=freq[i];T=1350;L=905
 name=f'raw/{i}_{k}_{m}.npz' if k>=0 else f'raw/{i}_selected_{h}.npz'
 if Path(name).exists():return
 start=time.time()
 t=np.arange(round(T/dt)+2)*dt
 c=np.loadtxt('selected.txt') if k<0 else (np.eye(n)[k]+(np.eye(n)[m] if m!=k else 0))
 a,u,z=(.016*(b@c) for b in history(t))
 d=np.load(f'native_{w}_4.npz')
 Q=(1-d['X'][-1].mean())*d['r'][-1]
 r=np.arange(round(L/h)+2)*h;mask=r>d['r'][-1]
 base=CubicSpline(d['r'],np.stack([d['X']-1,d['P']],axis=0),axis=1)(r)
 base[0,mask]=-Q/r[mask,None,None];base[1,mask]=0.
 data=(base*r[None,:,None,None]).tobytes()+np.stack([a*predict(w,90)[2],z,z,u,u*0],axis=1).tobytes()
 raw=subprocess.check_output(['./grid',*map(str,[h,dt,L,T,0])],input=data)
 y=np.frombuffer(raw,dtype=float).reshape(-1,22)
 W=y[:,:10].reshape(-1,2,5)@np.exp(4j*np.pi*np.arange(5)/5)
 np.savez(name,W=W,x=y[:,11]/y[:,10],R=y[:,12:].reshape(-1,2,5)@np.exp(4j*np.pi*np.arange(5)/5))
 print(name,time.time()-start,flush=True)
if __name__=='__main__':
 jobs=[(i,k,m,1,.05) for k in range(n) for m in range(k,n) for i in range(4)]
 if len(sys.argv)>1:jobs=[(i,-1,-1,h,dt) for i in range(4) for h,dt in [(1,.05),(.5,.025)]]
 with ThreadPoolExecutor(32) as p:list(p.map(run,jobs))
