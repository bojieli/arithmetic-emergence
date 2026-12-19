import numpy as np,subprocess as sp,concurrent.futures as cf
from pathlib import Path
def mode(r,j):
 x=np.arange(5);U=np.roll(np.eye(5),-1,axis=0)
 e,V=np.linalg.eigh(np.diag(4-2*np.cos(2*np.pi*r*x/5))-U-U.T)
 u=V[:,j,None]*np.cos(2*np.pi*r*x[None,:]/5)
 u*=np.sign(u.flat[np.argmax(abs(u))])/np.mean(u*u)**.5
 assert abs(np.mean(u*u)-1)<1e-12
 return e[j]**.5,u
def bump(x):return np.where(abs(x)<32,np.cos(np.pi*x/64)**4,0.)
def plans():
 return dict(main={},reverse=dict(A=-.002),half=dict(A=.001),twice=dict(A=.004),small=dict(B=.00005),left=dict(d=-96),free=dict(a=0.),wide=dict(N=1024),fine=dict(h=1/32),source2=dict(s=(2,1)),probe1=dict(p=(1,0)),probe4=dict(p=(2,4)))
def config(**kw):return dict(dict(A=.002,B=.0001,d=96,a=1.,N=512,h=1/16,s=(1,4),p=(2,0)),**kw)
def ids(c):
 a,b,d,h,n,s,p,g=[c[k]for k in ['A','B','d','h','N','s','p','a']]
 return [(n,h,g,aa,bb,d if bb else 0,s if aa else None,p if bb else None)for aa,bb in [(a,b),(a,-b),(a,0.),(0.,b),(0.,-b)]]
def solve(job):
 n,h,g,a,b,d,s,p=job
 x=np.arange(n)-n//2
 u=np.zeros((2,n,5,5))
 if a:u[1]+=a*bump(x)[:,None,None]*mode(*s)[1]
 if b:u[1]+=b*bump(x-d)[:,None,None]*mode(*p)[1]
 data=sp.check_output(['./field',str(n),str(h),str(g)],input=u.tobytes())
 print(job,flush=True);return np.frombuffer(data,dtype=float).reshape(25,2,n,5,5)
if __name__=='__main__':
 jobs={}
 for k,kw in plans().items():
  for j in ids(config(**kw)):jobs.setdefault(j,len(jobs))
 Path('jobs.txt').write_text(repr(jobs))
 def execute(j):np.save('u'+str(jobs[j])+'.npy',solve(j))
 with cf.ThreadPoolExecutor(max_workers=6)as pool:list(pool.map(execute,jobs))
