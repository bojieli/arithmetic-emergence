from pathlib import Path
import subprocess, tempfile,hashlib,json,numpy as np
from scipy.fft import dst
exec(Path('analyze.py').read_text().split('def stats(')[0])
s=Path('coupling.cu').read_text()
source='#define __device__\n#define __constant__\n'+s[:s.index('#define CK')].replace('#include <cuda_runtime.h>','')+'constexpr double B=.95/4;\n'+s[s.index('int main('):s.index(' double *a,*v;size_t bytes')]+'''
 fwrite(x.data(),8,L,stdout);fwrite(p.data(),8,L,stdout);
}
'''
B=.95/4
M=(4*np.eye(125)-truth)/8
assert np.allclose(M,M.T)
e,U=np.linalg.eigh(M)
assert e.min()>-1e-12
e=np.maximum(e,0)
def sample(name,exe):
 args=Path(name).stem.split('_')
 h=float(args[1]);d=float(args[2]);seed=int(args[-1])
 raw=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 a=raw[:,4]
 y,v=np.frombuffer(subprocess.check_output([exe,*args]),dtype='<f8').reshape(2,-1,125)
 n=len(y)-1
 j=round(10/h)
 assert abs((1+y[j-1:j+2]/(h*np.arange(j-1,j+2)[:,None])).ravel()-a[0,13:]).max()<1e-12
 assert abs(y[1]@proj/h-(a[0,5:9:2]+1j*a[0,6:9:2])).max()<1e-12
 assert abs(v[1]@proj/h-(a[0,9:13:2]+1j*a[0,10:13:2])).max()<1e-12
 x=y-y.mean(1,keepdims=True);p=v-v.mean(1,keepdims=True)
 assert max(abs(x[-1]).max(),abs(p[-1]).max())<1e-12
 x[-1]=0;p[-1]=0
 ids=np.arange(1,n)[:,None]
 z=x[1:-1]*(2+(y[1:-1]+y[1:-1].mean(1,keepdims=True))/(ids*h))
 def gradient(q,i):
  return (q[1:]*i-q[:-1]*(i+1))/np.sqrt(i*(i+1))/h
 grad=gradient(x[1:],ids)
 native=.5*h/125*((p[1:-1]**2).sum()+B*(grad**2).sum()+.25*((z@M)*z).sum())
 assert abs(native/a[0,1]-1)<1e-9,(native,a[0,1])
 X=dst(x[1:-1]@U,type=1,axis=0,norm='ortho')
 P=dst(p[1:-1]@U,type=1,axis=0,norm='ortho')
 omega=np.sqrt(4*B/h**2*np.sin(np.pi*ids/(2*n))**2+e)
 energy=.5*h/125*((omega*X)**2+P**2).sum()
 direct=.5*h/125*((p[1:-1]**2).sum()+B*(grad**2).sum()+((x[1:-1]@M)*x[1:-1]).sum())
 assert abs(energy/direct-1)<1e-10
 i=np.arange(1,round(24/h)+2)[:,None]
 S=np.sqrt(2/n)*np.sin(np.pi/n*i*ids.T)
 f=1/(2-np.cbrt(2.));g=1-2*f
 def advance(u,v):
  u=u+v*(d*f/2)
  for coef,drift in [(f,(f+g)/2),(g,(f+g)/2),(f,f/2)]:
   v=v-u*(omega**2)*(d*coef)
   u=u+v*(d*drift)
  return u,v
 aa,cc=advance(1.,0.)
 bb,dd=advance(0.,1.)
 assert np.max(abs(aa-dd))<1e-12 and np.max(abs(aa*dd-bb*cc-1))<1e-12
 assert np.all(bb>0) and np.all(cc<0)
 ss=np.sqrt(-bb*cc)
 theta=np.arctan2(ss,aa)
 freq=ss/bb
 for idx in [(0,0),(0,124),(n//2,42),(n-2,124)]:
  mat=np.array([[aa[idx],bb[idx]],[cc[idx],dd[idx]]])
  count=int(9600/d)
  c=np.cos(count*theta[idx]);s=np.sin(count*theta[idx])
  assert np.max(abs(np.linalg.matrix_power(mat,count)-[[c,s/freq[idx]],[-s*freq[idx],c]]))<1e-6
 out=[]
 for t in [0,768,2400,4800,8400,9600]:
  c=np.cos(omega*t);s=np.sin(omega*t)
  q=S@(X*c+P*s/omega)
  vel=S@(P*c-X*s*omega)
  arg=theta*round(t/d)
  co=np.cos(arg);si=np.sin(arg)
  Q=X*co+P*si/freq
  V=P*co-X*si*freq
  q2=S@Q;v2=S@V
  drift=abs(.5*h/125*((omega*Q)**2+V**2).sum()/energy-1)
  H2=.5*(v2**2+e*q2**2).sum(1)
  G2=.5*B*(gradient(q2,i[:-1])**2).sum(1)
  if t==0:
   assert abs(q@U.T-x[1:len(q)+1]).max()<1e-10
   assert abs(vel@U.T-p[1:len(q)+1]).max()<1e-10
  H=.5*(vel**2+e*q**2).sum(1)
  G=.5*B*(gradient(q,i[:-1])**2).sum(1)
  for R,k in [(12,3),(24,2)]:
   local=h/125*(np.clip(R/h+.5-i[:,0],0,1)@H+G[:round(R/h)-1].sum())
   step=h/125*(np.clip(R/h+.5-i[:,0],0,1)@H2+G2[:round(R/h)-1].sum())/energy
   out.append(dict(step=step,change=abs(step-local/energy),drift=drift,seed=seed,h=h,dt=d,time=t,radius=R,initial=energy,initialNative=native,free=local/energy,commonDenom=local/native,native=a[2*t,k]/a[0,1]))
 return hashlib.sha256(raw).hexdigest(),out
with tempfile.TemporaryDirectory(dir='/dev/shm') as folder:
 exe=folder+'/launch'
 subprocess.run(['g++','-std=c++17','-O2','-I.','-x','c++','-','-o',exe],input=source.encode(),check=True)
 print(json.dumps({n:sample(n,exe) for n in names},allow_nan=False))
