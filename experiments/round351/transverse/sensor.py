from continuous import *
from leading import ref,sites,alts
from scipy.fft import dct
from numpy.polynomial.chebyshev import chebval
from itertools import combinations
times=np.array([4.,8.,12.,16.,24.,28.,30.,32.])
planes=np.array([0.,8.,32.])
columns=[(x%5)*5+1 for x in sites]
panel=[ref]+alts
def matrix(labels):
 M=np.broadcast_to(np.eye(25,dtype=complex)*4,(len(labels),2,25,25)).copy()
 f=np.array([list(map(int,tag)) for tag in labels])
 for j in range(25):
  x,y=divmod(j,5)
  for h in (-1,1):
   M[:,:,j,5*((x+h)%5)+y]=-1
   M[:,:,j,5*x+(y+h)%5]=-np.exp(2j*np.pi*f[:,x,None]*h*np.array([1,2])/5)
 return M
def weights(carrier):
 x=np.arange(N)*L/N;x[x>L/2]-=L
 k=np.arange(N//2+1)*2*np.pi/L
 m=sum(k<=60.)
 p=2*np.fft.rfft(bump(R,carrier,x)[0]).real/N;p[0]*=.5;p[-1]*=.5
 allowance=2*(np.sum(abs(p[m:]))+2*tail(carrier))
 return k[:m],np.cos(np.outer(planes,k[:m]))*p[:m],float(allowance)
def scalar(lam,k,G):
 a=lam.shape;u=lam.ravel()
 H=np.sqrt(mu*u[:,None]+(c*k)**2)
 return np.stack([np.cos(t*H)@G.T for t in times],axis=-1).reshape(*a,len(planes),len(times))
def get(V,lam,k,G,degree=64):
 nodes=np.cos(np.pi*np.arange(degree+1)/degree)
 F=scalar(4*(1+nodes),k,G)
 U=dct(F,type=1,axis=0)/degree;U[[0,-1]]*=.5
 M=chebval(lam/4-1,U).transpose(2,3,4,0,1)
 R=(V*V[:,:,0,None,:].conj())@M.reshape(*M.shape[:3],-1)
 return R.reshape(*R.shape[:-1],len(planes),len(times))
def scan(D,hidden):
 A=D[0];B=D[1:]
 S=[list(combinations(columns,i)) for i in (1,2,3,4)]
 groups={'return':[0],'all':list(range(25)),**{' '.join(map(str,q)):list(q) for ss in S for q in ss}}
 out={}
 for select in ('first','both','all'):
  stop={'first':1,'both':2,'all':3}[select]
  gain=np.zeros((len(alts),len(groups)))+np.inf
  for b in range(1 if hidden else 5):
   diff=abs(abs(A)-abs(B)) if hidden else abs(A-B*np.exp(-2j*np.pi*b*np.array([1,2])[:,None,None,None]*(np.arange(25)%5)[None,:,None,None]/5))
   y=diff[:,:,:,:stop,:].max(axis=(1,3,4))
   gain=np.minimum(gain,np.stack([y[:,q].max(axis=1) for q in groups.values()],axis=1))
  out[select]={key:dict(peak=float(v.min()),tag=alts[np.argmin(v)],miss=int(np.sum(v<=2.e-6))) for key,v in zip(groups,gain.T)}
 return out
if __name__=='__main__':
 lam,V=np.linalg.eigh(matrix(panel));O={}
 for carrier in (4,8,16,32):
  k,G,cost=weights(carrier)
  D=get(V,lam,k,G)
  E=get(V,lam,k,G,96)
  error=float(np.max(abs(D-E)))
  print(carrier,'interpolation',error,'spatial',cost,flush=True)
  X=dict(error=error,spatial=cost)
  for h in (0,1):
   X[h]=scan(E,h)
   print(carrier,h,[(key,X[h]['all'][key]) for key in ('return',' '.join(map(str,columns)),'all')],flush=True)
  O[carrier]=X
 Path('sensor.json').write_text(json.dumps(O))
