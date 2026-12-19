import numpy as np,subprocess,sys,time,os
from pathlib import Path
family,mode=sys.argv[1:3]
d=np.load(family+'.npz');eps=float(sys.argv[3]);w=float(d['w'])
v={'rest':0.,'kick':.5,'medium':.3,'strong':.7}[mode]
g=1/np.sqrt(1-v*v) if False else 1.
x,y=np.indices((5,5));idx=np.arange(25);opp=(5*((-x)%5)+(-y)%5).ravel()
lookup=np.searchsorted(idx[idx<=opp],np.minimum(idx,opp))
A,B=[d[name].transpose(2,1,0).copy() for name in ['A','B']]
def run(T,h,dt,pad):
 name=f'{family}_{mode}_{eps}_{T}_{h}_{dt}_{pad}.npz'
 if Path(name).exists():return
 start=time.time()
 nr=int(np.ceil((1.08*T+pad)/h))+1
 nz=2*int(np.ceil((T*(1.08+v)+pad)/h))+1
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
    if False:b+=interp(B,2*j-1)*co-interp(B,2*j)*si
   if False:p=g*(p-v*cost*b)
   for m in np.flatnonzero(lookup==l):
    i=(m%5*5+m//5)*5+c
    X[0,i]=q;X[1,i]=p
 if Path('map.npy').exists():U=np.load('map.npy')
 else:U=np.eye(125)
 for i in range(2):
  Aflat=X[i].reshape(125,-1)
  for j in range(0,nr*nz,8192):
   p=Aflat[:,j:j+8192]
   p[:]=U@p
 del Aflat,p
 print(name,'ready' ,time.time()-start,flush=True)
 with subprocess.Popen(['./evolve',*map(str,(nr,nz,T,h,dt))],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as proc:
  proc.stdin.write(memoryview(X).cast('B'));proc.stdin.close()
  del X
  W=np.empty((T+1,25,nz),complex)
  for it in range(T+1):
   a=np.frombuffer(proc.stdout.read(nz*125*8),float).reshape(25,5,nz)
   W[it]=np.einsum('acx,c->ax',a,np.exp(4j*np.pi*np.arange(5)/5))/5
  assert proc.wait()==0 and np.isfinite(W).all()

 if True:
  h=z[1]-z[0]
  i=np.arange(len(W));I=np.empty((len(W),len(z)))
  for lo in range(0,len(W),50):I[lo:lo+50]=(abs(W[lo:lo+50])**2).sum(1)
  j=I.argmax(1);l,m,r=I[i,j-1],I[i,j],I[i,j+1]
  peak=z[j]+.5*h*(l-r)/(l-2*m+r)
  centroid=I@z/I.sum(1)
  def sample(x):
   q=np.searchsorted(z,x)-1
   y=(x-z[q])/h
   result=0
   for a in range(-3,5):
    fac=np.prod([(y-b)/(a-b) for b in range(-3,5) if b!=a],axis=0)
    result=result+W[i,:,q+a]*fac[:,None]
   return result
  def read(x):
   w=sample(x)
   amp=np.linalg.norm(w,axis=1)
   phase=np.r_[0,np.angle((w[1:]*w[:-1].conj()).sum(1)).cumsum()]
   return amp,phase
  amp,phase=read(peak);ac,pc=read(centroid)
  np.savez(name+'.tmp',peak=peak,centroid=centroid,amp=amp,phase=phase,ac=ac,pc=pc)

 os.replace(name+'.tmp.npz',name)
 print(name,'done',time.time()-start,flush=True)
run(1000,float(sys.argv[4]),float(sys.argv[5]),70)
