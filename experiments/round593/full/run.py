from pathlib import Path
import numpy as np,subprocess,io,sys,tempfile,time
from concurrent.futures import ThreadPoolExecutor
from scipy.interpolate import CubicSpline
def profile(fam,w,r):
 x,y=np.indices((5,5))
 if fam=='mixed':
  data=np.load(f'../../round486/mixed/rawm{w}_0.5_500.0_4_0.npz')
  X=data['A']
  i=5*x+y
  j=5*((-x)%5)+(-y)%5
  lookup=np.searchsorted(i[i<=j],np.minimum(i,j))
  a=np.moveaxis(X[:,:,lookup],1,0)
  A=[a[0]]+[a[2*j-1]+1j*a[2*j] for j in range(1,5)]
 else:
  data=np.load(f'../../round466/native/fine_{w}_4.npz')
  X=data['X'][:,x,:]
  A=[X[...,0],X[...,1]/np.sqrt(2)]+[(X[...,2*j-2]+1j*X[...,2*j-1])/np.sqrt(2) for j in range(2,5)]
 rr=data['r']
 a=np.array(A).transpose(0,2,3,1)
 a=CubicSpline(np.r_[-rr[0],rr],np.concatenate((a[...,:1],a),axis=-1),axis=-1)(r)
 a[2:]*=np.cos(.5*np.pi*np.clip((r-200)/80,0,1))**2
 if fam=='vac':a[0]=1;a[1:]=0
 return a
def sample(a,t):
 x=a[0].real[:,:,None,:].copy();p=np.zeros_like(x)
 for j in range(1,5):
  v=a[j,:,:,None,:]*np.exp(1j*j*(4*np.pi*np.arange(5)/5-t))[:,None]
  x=x+2*v.real;p=p+2*j*v.imag
 return x,p
def check(fam,w,a,h):
 if fam=='vac':return
 f=f'../../round486/mixed/m{w}_0.5_500.0_4_0.npz' if fam=='mixed' else f'../../round466/native/native_{w}_4.npz'
 d=np.load(f)
 x,p=sample(a,0)
 for key,v in [('X',x),('P',p*w)]:
  target=d[key][::int(h*4)][:v.shape[-1]]
  if fam=='pure':target=target[:,:,None,:]
  assert np.max(abs(target-np.moveaxis(v,-1,0)))<1e-11
def case(job):
 fam,w,h,R,S,cycles,seedlist=job
 L=int(R/h)+1
 r=np.arange(L)*h
 a=profile(fam,w,r)
 check(fam,w,a,h)
 with tempfile.NamedTemporaryFile() as f:
  for i in range(S//5):np.ascontiguousarray(sample(a,i*2*np.pi/S)[0]).tofile(f)
  f.flush()
  def run(spec):
   k,cmp,seed=spec;tag=f'{fam}_{w}_{h}_{R}_{S}_{cycles}_{k}_{cmp}_{seed}'
   out=Path('traces')/(tag+'.npz')
   if out.exists():return
   t0=time.time()
   M=cycles if seed else 4
   s=subprocess.check_output(['./tangent',f.name,str(L),str(S),str(M),str(h),str(2*np.pi/(w*S)),str(k),str(cmp),str(seed)])
   b=np.loadtxt(io.BytesIO(s))
   assert np.isfinite(b).all() and abs(b[-1,0]*w/2/np.pi-M)<1e-6
   np.savez_compressed(out,y=b)
   print(tag,round(time.time()-t0,2),np.sqrt(b[-1,1]/b[0,1]),flush=True)
  with ThreadPoolExecutor(4) as pool:
   list(pool.map(run,[(k,c,seed) for seed in seedlist for k in ([0,1,2] if seed==3 or (not seed and S==100) or (seed==2 and fam=="pure") else [1,2]) for c in [0,1] if (seed!=3 or (k==0 and c==0)) and not (seed==2 and k==0 and c==1)]))
if __name__=='__main__':
 Path('traces').mkdir(exist_ok=True)
 for w in [.394591845,.407]:
  for fam in ['pure','mixed']:
   case((fam,w,1,140,100,160,[0,1]))
 case(('vac',.394591845,1,140,100,160,[0]))
 for h,R,S in [(1,140,200),(.5,140,200),(1,220,100)]:
  for fam in ['pure','mixed']:
   case((fam,.394591845,h,R,S,160,[0,1]))
