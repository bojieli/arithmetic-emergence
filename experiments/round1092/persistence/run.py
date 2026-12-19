import numpy as np,subprocess,sys,time,os
from pathlib import Path
family,motion,case=sys.argv[1:4]
mode='rest' if motion=='rest' else 'boost' if case=='B' else 'kick'
d=np.load(family+'.npz');w=float(d['w'])
v=dict(rest=0,boost=.5,kick=.5,slow=.1)[mode]
g=1/np.sqrt(1-v*v) if mode=='boost' else 1.
x,y=np.indices((5,5));idx=np.arange(25);opp=(5*((-x)%5)+(-y)%5).ravel()
lookup=np.searchsorted(idx[idx<=opp],np.minimum(idx,opp))
A,B=[d[name].transpose(2,1,0).copy() for name in ['A','B']]
def run(T,h,dt,pad):
 name=f'{family}_{motion}_{case}_{T}_{h}_{dt}'
 if Path(name+".npz").exists():return
 start=time.time()
 nr=int(np.ceil((T+pad)/h))+1
 nz=2*int(np.ceil((T*1.5+pad)/h))+1
 z=(np.arange(nz)-nz//2)*h
 r=np.hypot(np.arange(nr)[:,None]*h,g*z)
 k=np.minimum((r/.02).astype('i'),19999);frac=np.minimum(1,r/.02-k)
 cost=g*z/np.maximum(r,1.e-12)
 X=np.empty((2,125,nr,nz))
 outer=r>=400
 for l in range(13):
  def interp(arr,j):
   row=arr[l,j]
   val=row[k]*(1-frac)+row[k+1]*frac
   val[outer]=0 if j else (A[:,0,-1].mean()*400/r[outer] if arr is A else -A[:,0,-1].mean()*400/r[outer]**2)
   return val
  base=interp(A,0);deriv=interp(B,0)
  for c in range(5):
   q=base.copy();b=deriv.copy();p=np.zeros_like(q)
   for j in range(1,5):
    th=j*(4*np.pi*c/5+w*g*v*z)
    co=2*np.cos(th);si=2*np.sin(th)
    re=interp(A,2*j-1);im=interp(A,2*j)
    q+=re*co-im*si;p+=j*w*(re*si+im*co)
    if mode=='boost':b+=interp(B,2*j-1)*co-interp(B,2*j)*si
   if mode=='boost':p=g*(p-v*cost*b)
   for m in np.flatnonzero(lookup==l):
    i=(m%5*5+m//5)*5+c
    X[0,i]=q;X[1,i]=p
 if case=='C':X*=.1
 if case=='D':
  for i in range(0,125,5):
   x=X[:,i:i+5];x+=.15*(x-x.mean(axis=1,keepdims=True))
 if case=='E':X-=X.mean(axis=1,keepdims=True)
 print(name,'ready',time.time()-start,flush=True)
 with subprocess.Popen(['./evolve',*map(str,(nr,nz,T,h,dt))],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as proc:
  proc.stdin.write(memoryview(X).cast('B'));proc.stdin.close()
  del X
  W=np.empty((T+1,25,nz),complex)
  for it in range(T+1):
   a=np.frombuffer(proc.stdout.read(nz*125*8),float).reshape(25,5,nz)
   W[it]=np.einsum('acx,c->ax',a,np.exp(4j*np.pi*np.arange(5)/5))/5
  shape=(T//10+1,1+int(np.ceil(64/h)),nz)
  E=np.frombuffer(proc.stdout.read(int(np.prod(shape))*8),float).reshape(shape)
  assert np.all(np.isfinite(E)) and np.min(E)>=0
  assert proc.wait()==0 and np.isfinite(W).all()

 np.save(name+'.energy.npy',E)
 np.savez(name+'.tmp',z=z,W=W)
 os.replace(name+'.tmp.npz',name+'.npz')
 print(name,'done',time.time()-start,flush=True)
run(int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),96)
