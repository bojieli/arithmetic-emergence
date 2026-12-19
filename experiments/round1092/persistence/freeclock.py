from pathlib import Path
import numpy as np,sys
h=float(sys.argv[1])
s=Path('linear.py').read_text().replace('h=1.25;','')
s=s[:s.index("for tag in")]
exec(s)
def calc():
 A=[];B=[]
 for tag in ['pure','mixed','weak']:
  d=np.load('../../round494/moving/'+tag+'.npz');a=d['A'];w=float(d['w'])
  q=(a[:,1]-1j*a[:,2])[:,lookup]
  b=q@q[0].conj()/np.linalg.norm(q[0])**2
  rr=np.arange(len(b))*.02
  p=np.interp(np.hypot(r[:-2,None],z),rr,b,right=0.)
  for mode in ['rest','motion']:
   u=p*np.exp(-1j*w*z*(v if mode=='motion' else 0))
   start=fft(u,axis=1)
   coef=U[0,:,None]*(V@start)
   A.append(coef);B.append(coef*w)
 return np.array(A),np.array(B)
a,b=calc()
n=round(1/dt)
step=np.cos(theta.real*n)
si=dt*np.sin(n*theta.real)/np.sin(theta.real)
# Contract radial sums for all six cases as a matrix product per axial wavenumber.
out=np.zeros((6,T+1,len(z)),complex)
for lo in range(0,len(z),12):
 hi=min(lo+12,len(z));p=step[:,lo:hi];q=si[:,lo:hi]
 K=np.empty((2,T+1,len(p),hi-lo))
 K[0,0]=1;K[0,1]=p;K[1,0]=0;K[1,1]=q
 for i in range(2,T+1):K[:,i]=2*p*K[:,i-1]-K[:,i-2]
 for j in range(hi-lo):
  g=K[0,:,:,j].copy();f=K[1,:,:,j].copy()
  i=j+lo
  out[:,:,i]=(g@a[:,:,i].T+1j*f@b[:,:,i].T).T
L=len(z);axis=ifft(out,axis=2)
exec(Path('score.py').read_text().split('rows=[]')[0])
s=Path('reduce.py').read_text()
s=s[s.index(' I=np.sum'):s.index(' assert np.all(np.isfinite(result))')]
exec('def track(W):\n'+s+' return {"data":result}')
for i,tag in enumerate(['pure','mixed','weak']):
 a,c=[track(axis[2*i+j,:,None,:]) for j in [0,1]]
 x=clocks(a,c)
 print(tag,h,*(f'{k}={x[k]:.8g}' for k in ['ppm','early_ppm','late_ppm','age_ppm','cent_ppm','min_amp','time_pass','v']),flush=True)
 np.savez_compressed(f'free_{tag}_{h}.npz',rest=a['data'],motion=c['data'])
