from sensor import *
from scipy.special import j1
from numpy.polynomial.legendre import leggauss
def block(tag):
 out=[]
 for j in (1,2):
  val=[];amp=[]
  for s in range(5):
   v=np.arange(5)
   M=np.diag(4-2*np.cos(2*np.pi*(s+j*np.array(list(map(int,tag))))/5))
   M[v,(v+1)%5]=-1;M[v,(v-1)%5]=-1
   l,V=np.linalg.eigh(M)
   val.extend(l*mu)
   amp.append((V*np.conj(V[0]))[:,None,:]*np.exp(2j*np.pi*s*v/5)[None,:,None]/5)
  out.append((np.asarray(val),np.concatenate(amp,axis=2).reshape(25,25)))
 return out
def causal(tag):
 result=np.zeros((4,2,25,3,8),complex)
 z,h=leggauss(32)
 for j,(lam,M) in enumerate(block(tag)):
  for i,x in enumerate(planes):
   for s,t in enumerate(times):
    low=max(-20.,x-c*t);high=min(20.,x+c*t)
    if low>=high:continue
    n=math.ceil((high-low)*2)
    u=((np.arange(n)[:,None]+(1+z)/2)*(high-low)/n+low).ravel()
    r=np.sqrt(np.maximum(0,lam[:,None]*(t*t-((x-u)/c)**2)))
    W=np.tile(h*(high-low)/(2*n),n)
    K=-t/(2*c)*lam[:,None]*np.divide(j1(r),r,out=np.full_like(r,.5),where=r!=0)
    for a,carrier in enumerate((4,8,16,32)):
     v=bump(20.,carrier,u)[0]
     edge=.5*sum(bump(20.,carrier,np.array([x-c*t,x+c*t]))[0])
     result[a,j,:,i,s]=M@(edge+K@(W*v))
 return result
if __name__=='__main__':
 data=json.loads(Path('sensor.json').read_text())
 labels=[ref]+sorted(set(row['tag'] for item in data.values() for mode in ('0','1') for row in item[mode]['all'].values()))
 V=np.stack([causal(tag) for tag in labels])
 lam,U=np.linalg.eigh(matrix(labels))
 O={}
 for i,carrier in enumerate((4,8,16,32)):
  k,G,cost=weights(carrier)
  A=get(U,lam,k,G,96)
  err=float(np.max(abs(A-V[:,i])))
  print(carrier,len(labels),err,cost,flush=True)
  assert err<=cost+1.e-11
  O[carrier]=dict(err=err,labels=labels)
 Path('audit.json').write_text(json.dumps(O))
