from verifyseries import *
def evolve(tag,j,k):
 L=np.eye(25,dtype=complex)*4
 for i in range(25):
  m,s=divmod(i,5)
  for h in (-1,1):
   L[i,5*((m+h)%5)+s]=-1
   L[i,5*m+((s+h)%5)]=-np.exp(2j*np.pi*j*h*int(tag[m])/5)
 H=-mu*L[None,:,:]-(c*k[:,None,None])**2*np.eye(25)
 I=np.broadcast_to(np.eye(25),H.shape)
 C,S=I.copy(),I.copy()
 X=I
 for m in range(1,21):
  X=(H@X)/((2*m-1)*(2*m)*4)
  C=C+X;S=S+X/(2*m+1)
 S=S/2
 HS=H@S
 U=np.zeros((len(k),25,1),complex);U[:,0]=1;V=np.zeros_like(U)
 out=[U[:,0,0]]
 for i in range(64):
  U,V=C@U+S@V,HS@U+C@V
  out.append(U[:,0,0])
 return np.asarray(out)
@lru_cache(None)
def probe(tag):
 h=.2
 z=2+h*np.exp(2j*np.pi*np.arange(64)/64)
 k=np.arange(513)*2/512
 u=np.r_[k,z]
 t=np.arange(65)/2
 M=np.stack([evolve(tag,j,u) for j in (1,2)])
 A=sysmat(M,u,False,False)
 err=float(np.max(abs(A[:,:513]-sysmat(responses(tag,k,t,False),k,False,False))))
 coeff=np.fft.fft(A[:,513:],axis=1)[:,:12]/64
 jets=coeff*np.array([factorial(i)/h**i for i in range(12)])
 diff=float(np.max(abs(jets-deriv(tag,t).reshape(-1,12))/(c*32+8)**np.arange(12)))
 print(tag,err,diff,flush=True)
 assert err<1.e-11 and diff<1.e-8
 return A[:,:513].real,jets.real,err,diff
def check(key,w):
 rev,tag,sw=key.split('/')
 def evaluate(tag,sw):
  A,E,e,d=probe(tag)
  if sw:
   A=A.reshape(2,2,65,-1)[:,::-1].reshape(260,-1);E=E.reshape(2,2,65,-1)[:,::-1].reshape(260,-1)
  return A,E
 X=evaluate('01234',False);Y=evaluate(tag,int(sw))
 if rev=='1':X,Y=Y,X
 def lower(pair,v,g):
  A,E=pair
  r=np.r_[v[:130],g*v[130:]]
  cfs=cosine((r@A)[None])[0]
  return approx(cfs)-2*tail(r@E,512,np.sum(abs(r)))
 return min(lower(X,w,g) for g in ([1] if rev=='2' else [0,.5]))+lower(Y,-w,1 if rev=='2' else .5)
if __name__=='__main__':
 G=json.loads(Path('series.json').read_text());D=json.loads(Path('weights.json').read_text())
 out={}
 for rev in ('0','1','2'):
  for key in sorted((s for s in G if s[0]==rev),key=lambda s:G[s]['lower'])[:3]:
   w=np.zeros(260)
   for i,x in D[key]['w'].items():w[int(i)]=x
   v=check(key,w)
   print(key,v,G[key]['lower'],flush=True)
   assert abs(v-G[key]['lower'])<2.e-10
   out[key]=v
 Path('direct.json').write_text(json.dumps(out))
