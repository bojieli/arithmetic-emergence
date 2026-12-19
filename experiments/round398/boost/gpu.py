import cupy as cp,numpy as np,sys,time
from pathlib import Path
h,mu,dt,box=map(float,sys.argv[1:5])
seed=int(sys.argv[5]) if len(sys.argv)>5 else 0
start=time.time()
R=32
n=int(np.ceil(box*R/h/10)*10)
def initialize():
 src=Path('refine.py').read_text()
 body=src[src.index(' N=int'):src.index(' mu=float')].replace('np.','cp.').replace('N=int(cp.ceil(box*R/h/10)*10)','N=n')
 ns=globals().copy()
 exec('def init():\n'+body+' return q,p',ns)
 return ns['init']()
q,p=initialize()
assert q.dtype==cp.float64 and q.flags.c_contiguous
tmp=cp.empty_like(q)
cp.get_default_memory_pool().free_all_blocks()
m=cp.RawModule(code=Path('ops.cu').read_text(),options=('-std=c++17',))
advance=m.get_function('advance');observe=m.get_function('observe')
grid=((n*n*5+127)//128,);args=(np.int32(n),np.float64(h),np.float64(mu*mu))
def step(kick,drift):
 global q,tmp
 advance(grid,(128,),(q,p,tmp,*args,np.float64(kick),np.float64(drift)))
 q,tmp=tmp,q
def read():
 buf=cp.empty((6,q.size))
 observe(grid,(128,),(q,p,buf,*args))
 E,Kw,KH,KL,C,edge=cp.sum(buf,axis=1).get()
 del buf
 power=float(cp.sum(q*q+p*p))
 # The independent momentum and rotation use a spectral derivative on each residue.
 nf=n//5
 k=2j*cp.pi*cp.fft.fftfreq(nf,5*h)
 x=(cp.arange(n)-n//2)*h
 vals=[]
 for axis in (0,1):
    P=cp.zeros((),dtype='d');J=cp.zeros((),dtype='d')
    for a in range(5):
        ind=(slice(a,None,5),slice(None),slice(None)) if axis==0 else (slice(None),slice(a,None,5),slice(None))
        d=cp.fft.ifft(cp.fft.fft(q[ind],axis=axis)*k.reshape((-1,1,1) if axis==0 else (1,-1,1)),axis=axis).real
        v=-p[ind]*d
        P+=v.sum();J+=(v*(x[None,:,None] if axis==0 else x[:,None,None])).sum()
    vals.extend([float(P),float(J)])
 px,jx,pw,jw=vals
 J=jx-jw
 return np.array([E,Kw,px,J,KH,KL,C,edge/power,float(cp.max(abs(q.mean(2)))),float(q.min())])
print('# h mu dt box N seed',h,mu,dt,box,n,seed,flush=True)
last=0
for t in [0,2,4,8,16,32,64]:
 if t:
    count=round((t-last)/dt)
    step(dt/2,dt)
    for i in range(count-1):step(dt,dt)
    step(dt/2,0.)
 last=t
 z=read()
 if not t:E0,K0,P0,J0=z[:4]
 E,K,P,J,KH,KL,C,edge,smin,qmin=z
 stats=[abs((C+K)/K0),abs((KL-J)/J0),abs((KH-P)/P0),E/E0-1,smin,edge,qmin,E0*h*h/5]
 assert np.isfinite(stats).all()
 print(t,*stats,time.time()-start,flush=True)
 cp.get_default_memory_pool().free_all_blocks()
