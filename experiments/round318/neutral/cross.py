from design import *
from scipy.linalg import solve_triangular
from scipy.interpolate import CubicSpline
np.seterr(over='raise')
threshold=json.loads(Path('design.json').read_text())['threshold']
ref=r['ref']
stub=json.loads(Path('refined.json').read_text())[2]
def groups(tag,j):
 a,p=spectrum(tag)
 x,idx=np.unique(a[:,j].ravel().round(12),return_inverse=True)
 return x,np.bincount(idx,weights=5*p[:,j].ravel())
def gaussian(tag,j,t):
 v,w=groups(tag,j)
 z,g=roots_hermitenorm(64)
 z=z[32:];g=2*g[32:]*z*z/math.sqrt(2*np.pi)
 F=np.sqrt(v[:,None]+(c*z/18)**2)
 return np.cos(np.outer(t,F.ravel()))@(w[:,None]*g).ravel()
def kernel(tag,j):
 v,w=groups(tag,j)
 U=np.linspace(0,1024,16385)
 z=np.sqrt(U[:,None]*v)
 phi=j1(z)/np.where(z>0,z,1.)
 phi[z==0]=.5
 return CubicSpline(U,phi@(w*v))
def shells(tag,t):
 h=stub['h']
 co=np.array(stub['negative'])
 end=stub['end']
 def G(t):
  x=c*t
  a,b=profile(x,h,co,end)
  return a+x*b
 z,w=roots_legendre(112)
 ker=[kernel(tag,j) for j in (0,1,2)]
 values=G(t)
 y=np.tile(values,(3,1))
 cuts=sorted(set([0,32]+[v/c for r in radii for v in (r-h,r+h) if v/c<32]))
 for lo,hi in zip(cuts,cuts[1:]):
  ids=t>lo
  a=t[ids,None]
  step=.5*(np.minimum(a,hi)-lo)
  s=lo+step*(1+z)
  W=step*w*G(s)
  for j,f in enumerate(ker):
   y[j,ids]-=t[ids]*np.sum(f((a-s)*(a+s))*W,axis=1)
 return y,values
def matrix(t,ids,f):
 x=t[ids,None]
 u=x*x-t**2
 mat=-x*f(np.maximum(0,u))*t[1]
 mat[u<0]=0.
 mat[:,0]*=.5
 mat[np.arange(len(ids)),ids]*=.5
 mat[np.arange(len(ids)),ids]+=1
 return mat
def run():
 t=np.arange(4097)/128
 records={tag:np.array([gaussian(tag,j,t) for j in range(3)]) for tag in tags}
 basewave=base(c*t);G=basewave[0]+c*t*basewave[1]
 records['mimic'],G2=shells('01034',t)
 assert np.max(abs((np.array([.2,.4,.4])@records['mimic'])[512::512]-stub['values']))<1.e-8
 gains={'ideal':[1]*5,'common':[7]*5,'bias':[1]+[1.1]*4,'antisym':[1,.8,1.3,.7,1.2],'suppressed':[1]+[.01]*4}
 ker=[kernel(ref,j) for j in range(3)]
 def affine(u):return .2*ker[0](u)+.4*(ker[1](u)+ker[2](u))
 out={}
 for stride in [16,4,1]:
  times0=t[::stride];m=len(times0)
  ids=np.arange(1,9)*((m-1)//8)
  neutral=matrix(times0,np.arange(m),ker[0])
  A=neutral[ids]
  B=matrix(times0,ids,affine)
  noise=float(np.max(abs(A).sum(axis=1)+abs(B).sum(axis=1)))
  C=solve_triangular(neutral,np.eye(m),lower=True)
  amp=float(np.max(abs(C).sum(axis=1)))
  direct=float(np.max(abs(B@C).sum(axis=1)))+1
  err=[float(np.max(abs(C@records[k][0,::stride]-gg[::stride]))) for k,gg in [(ref,G),('mimic',G2)]]
  result={}
  for name,gain in gains.items():
   gain=np.array(gain)
   v=np.fft.fft(gain).real[:3]/5;v[1:]*=2
   residual={}
   for tag,z in records.items():
    x=z[:,::stride]
    R=3.7*(np.array([.2,.4,.4])@x);S=v@x
    R/=R[0];S/=S[0]
    delta=A@R-B@S
    residual[tag]=float(np.max(abs(delta)))
   lim=min((k for k in tags if k!=ref),key=residual.get)
   error=sum(r['classes'][tag] for tag in tags if (residual[tag]<=threshold)!=(tag==ref))
   margin=min(threshold-residual[ref],residual[lim]-threshold,residual['mimic']-threshold)
   print(stride,name,residual[ref],lim,residual[lim],residual['mimic'],error,'margin',margin,flush=True)
   result[name]=dict(residual=residual,limit=lim,errors=error,margin=margin)
  print('stride',stride,'noise',noise,'inverse',amp,'inverse-pred',direct,'error',err,flush=True)
  out[stride]=dict(score=result,noise=noise,inverse=amp,inverse_prediction=direct,reconstruction=err)
 Path('results.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':run()
