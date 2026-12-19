from sensor import *
from config import tags,carriers
def prediction():
 M=matrix(tags)
 M0=matrix(['00000'])[0,0]
 lam,U=np.linalg.eigh(M);l,V=np.linalg.eigh(M0)
 assert min(l)>-1e-12
 l=np.maximum(l,0)
 T=np.exp(2j*np.pi*np.outer(np.arange(5),np.arange(1,3))/5)
 out=[]
 for carrier in carriers:
  k,G,cost=weights(carrier)
  z=get(U,lam,k,G,96)
  b=(V*V[0].conj())@scalar(l,k,G).reshape(25,-1)
  A=(2*np.einsum('rhxpt,zh->rtpxz',z,T).real+b.real.reshape(25,3,8).transpose(2,1,0)[None,:,:,:,None])/5
  out.append(A)
 return np.stack(out,axis=1)
if __name__=='__main__':Path('continuum.json').write_text(json.dumps(prediction().tolist()))
