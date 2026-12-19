from amplitude import *
from verify import direct
from math import factorial
def deriv(tag,t):
 # Derivatives of A(k) at the upper endpoint K=2. Taylor coefficients first.
 K=2.;P=[K**3,3*K*K,3*K,1.]
 rows=[]
 for j in (1,2):
  l,p=spec(tag,j)
  omega=np.sqrt((c*K)**2+l)
  T=t[:,None]
  q=[np.cos(T*omega),-np.sin(T*omega)*T*c*c*K/omega]
  B=[c*c*P[0]+l*K,c*c*P[1]+l,c*c*P[2],c*c*P[3]]
  for m in range(10):
   r=l*(m+1)*q[m+1]
   for s in range(1,min(m,3)+1):r-=B[s]*(m-s+2)*(m-s+1)*q[m-s+2]
   r-=T*T*c**4*sum(P[s]*q[m-s] for s in range(min(m,3)+1))
   q.append(r/((m+2)*(m+1)*B[0]))
  rows.append(np.stack([u@p for u in q],axis=1))
 E=np.stack(rows)
 J=np.stack([sum(E[:,:,m-s]*math.cos(8*K+s*np.pi/2)*8**s/factorial(s) for s in range(m+1)) for m in range(12)],axis=2)
 return np.stack((E,J))*np.array([factorial(m) for m in range(12)])
def tail(v,N,weight):
 # cosine coefficient absolute tail after 12 integrations by parts
 err=sum(abs(v[m])*(2/np.pi)**(m+1)/(m*N**m) for m in range(1,12,2))
 err+=2*weight*(1+4*mu*32**2)*((c*32+8)*2/(np.pi*N))**12*N/11
 return float(err)
def checkseries(D,N):
 k=np.arange(N+1)*2/N;t=np.arange(65)/2
 def make(tag,sw):
  A=sysmat(responses(tag,k,t,False),k,sw,False)
  E=deriv(tag,t)[:,::(-1 if sw else 1)].reshape(-1,12)
  assert np.max(abs(A[:,-1]-E[:,0]))<1e-12
  return A,E
 def value(w,P,g):
  A,E=P;m=len(w)//2
  x=np.r_[w[:m],w[m:]*g]
  q=cosine((x@A)[None])[0]
  tr=tail(x@E,N,np.sum(abs(x)))
  return approx(q),tr
 X=make('01234',0);O={}
 for j,tag in enumerate(tags):
  if tag=='01234':continue
  for sw in (0,1):
   Y=make(tag,sw)
   for rev,(A,B) in enumerate(((X,Y),(Y,X),(X,Y))):
    key=f'{rev}/{tag}/{sw}'
    if key not in D:continue
    w=np.zeros(260)
    for i,x in D[key]['w'].items():w[int(i)]=x
    assert np.sum(abs(w))<1+1.e-12
    b,eb=value(-w,B,1 if rev==2 else .5)
    v=[]
    for g in ([1] if rev==2 else [0,.5]):
     a,ea=value(w,A,g)
     v.append((a+b-2*(ea+eb),a+b,ea+eb))
    lo,raw,cost=min(v)
    O[key]=dict(lower=lo,raw=raw,tail=cost)
 for rev in ('0','1','2'):
  q=sorted((v['lower'],s) for s,v in O.items() if s.startswith(rev))
  print(rev,sum(x<=2.e-6 for x,k in q),q[:5],flush=True)
 return O
if __name__=='__main__':
 D=json.loads(Path('weights.json').read_text())
 Path('series.json').write_text(json.dumps(checkseries(D,512)))
