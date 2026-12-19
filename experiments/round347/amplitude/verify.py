from bounds import *
def direct(tag,j,k):
 L=np.eye(25,dtype=complex)*4
 for i in range(25):
  m,s=divmod(i,5)
  for h in (-1,1):
   L[i,5*((m+h)%5)+s]=-1
   L[i,5*m+((s+h)%5)]=-np.exp(2j*np.pi*j*h*int(tag[m])/5)
 # Stacked complex 25-site dynamics, u(0)=delta, u'(0)=0.
 H=-mu*L[None,:,:]-(c*k[:,None,None])**2*np.eye(25)
 I=np.broadcast_to(np.eye(25),H.shape)
 C,S=I.copy(),I.copy()
 X=I
 for m in range(1,13):
  X=(H@X)/((2*m-1)*(2*m)*64)
  C=C+X;S=S+X/(2*m+1)
 S=S/8
 HS=H@S
 U=np.zeros((len(k),25,1),complex);U[:,0]=1;V=np.zeros_like(U)
 out=[]
 for i in range(256):
  U,V=C@U+S@V,HS@U+C@V
  out.append(U[:,0,0])
 assert np.max(abs(np.asarray(out).imag))<1e-11
 return np.asarray(out).real
def check(pair,K,z):
 k=np.arange(round(K*z['step'])+1)/z['step']
 p=np.zeros(len(k))
 for i,x in z['p'].items():p[int(i)]=x
 assert min(p)>=0 and abs(sum(p)-1)<1.e-12
 w=np.zeros(256)
 for i,x in z['w'].items():w[int(i)]=x
 assert np.sum(abs(w))<=1+1e-12
 k=np.r_[k,np.random.default_rng(338).uniform(0,K,51)]
 tag,sw=pair.split('/')
 A=np.stack([direct(r['ref'],j,k)-direct(tag,3-j if sw=='1' else j,k) for j in (1,2)])
 d=np.max(abs(mat(pair,k,np.arange(1,257)/8)-A.reshape(-1,len(k))))
 tr=A[:,:,:len(p)]@p
 low=np.min(w@A[:,1::2].reshape(-1,len(k)))
 assert d<2.e-11 and low>=z['lower']-2.e-10
 assert abs(np.max(abs(tr))-z['grid'])<2.e-11 and np.max(abs(tr))<=z['upper']+2.e-11
 print(K,pair,'maxerr',d,'dual-grid',low,flush=True)
 return dict(history=tr.tolist(),min_dual=float(low),discrepancy=float(d))
if __name__=='__main__':
 D=json.loads(Path('bounds.json').read_text())
 out={K:{pair:check(pair,float(K),z) for pair,z in G.items() if 'p' in z} for K,G in D.items()}
 Path('verify.json').write_text(json.dumps(out))
