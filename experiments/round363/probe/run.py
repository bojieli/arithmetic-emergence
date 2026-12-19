import numpy as np,subprocess as sp,concurrent.futures as cf,time,json
from pathlib import Path
def mode(r,j,odd):
 x=np.arange(5);U=np.roll(np.eye(5),-1,axis=0)
 e,V=np.linalg.eigh(np.diag(4-2*np.cos(2*np.pi*r*x/5))-U-U.T)
 v=V[:,j]+V[(-x)%5,j]
 assert np.linalg.norm(v)>1
 v*=np.sign(v[0])
 p=2*np.pi*r*np.array([0,1,2,-2,-1])/5
 a=v[:,None]*(np.sin(p) if odd else np.cos(p))[None,:]
 a/=np.mean(a*a)**.5
 assert np.max(abs(a[(-x)%5][:,(-x)%5]-(-1 if odd else 1)*a))<1e-14
 return a
def config(**kw):
 return dict(dict(X=70,W=104,d=24,law=1,h=.125,A=.01,B=.0001,s=(1,3),p=(2,4)),**kw)
plans=dict(main={},off=dict(A=0),reverse=dict(A=-.01),half=dict(A=.005),source=dict(B=0),free=dict(law=0),freeoff=dict(law=0,A=0),left=dict(d=-24),leftoff=dict(d=-24,A=0),fine=dict(h=.0625),fineoff=dict(h=.0625,A=0),exact=dict(law=2),exactoff=dict(law=2,A=0),large=dict(X=100,W=144),largeoff=dict(X=100,W=144,A=0),weak=dict(B=.00005),weakoff=dict(B=.00005,A=0),band=dict(p=(1,2)),bandoff=dict(p=(1,2),A=0))
def run(item):
 key,kw=item;c=config(**kw);start=time.time()
 s,p=mode(*c['s'],False),mode(*c['p'],True)
 raw=sp.check_output(['./grid',*map(str,list(c.values())[:7])],input=s.tobytes()+p.tobytes())
 r=np.frombuffer(raw,dtype=float)
 np.savez_compressed(key+'.npz',trace=r[:-4].reshape(-1,15),info=r[-4:],src=s,probe=p,setup=json.dumps(c))
 print(key,round(time.time()-start,2),*r[-4:],flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(max_workers=10)as pool:list(pool.map(run,plans.items()))
