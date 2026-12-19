from candidates import *
from operators import spectrum,basis
t=np.arange(257)/8
k=np.arange(39)*2*np.pi/120
def finite(tag,d):
 K=K0/d**2
 x=.16*(K*np.sin(.1*k/d)**2+(1+K0-K)*np.sin(.5*k/d)**2)
 out=[]
 for j in (1,2):
  lam,p=spectrum(tag,d,j)
  u=basis((x[:,None]+lam).ravel(),160*d).reshape(-1,len(x),len(lam))@p
  out.append(u)
 return np.stack(out)
def get(tag):
 return sysmat(responses(tag,k,t,False),k,False,False)
if __name__=='__main__':
 A=get('01234');B=get('01214')
 p,q=bounded2(A,B,2)
 t=np.arange(257)/8
 common=json.loads(Path('common.json').read_text())
 u=np.zeros(len(k))
 for i,v in common['weights'].items():u[int(i)]=v
 z=np.zeros(len(k));z[0]=1
 profiles=[[u,u],[p,q],[z,z]]
 D={'profiles':[[x.tolist(),y.tolist()] for x,y in profiles]}
 for i,(x,y) in enumerate(profiles):
  print(i,'variation',sum(abs(x)),sum(abs(y)),'gaps',np.max(abs(A@x-B@y)),flush=True)
 for d in (1,2,4,8,16):
  M=finite('01234',d);N=finite('01214',d)
  D[d]=[]
  for x,y in profiles:
   R=np.array([[M@(x*np.cos(k*w)) for w in (0,8)],[N@(y*np.cos(k*w)) for w in (0,8)]])
   print(d,np.max(abs(R[0,0]-R[1,0])),np.max(abs(R[0]-R[1])),flush=True)
   D[d].append(R.tolist())
 Path('predict.json').write_text(json.dumps(D))
