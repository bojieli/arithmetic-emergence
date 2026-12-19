from linear import *
def compressed(tag,d,j):
 x,w=spectrum(tag,d,j)
 u,idx=np.unique(x.round(15),return_inverse=True)
 p=np.bincount(idx,weights=w)
 return u[p>1.e-15],p[p>1.e-15]
def make(d):
 cap=.04*(4*(1+K0)+8*K0/d**2)
 spec=[compressed(tag,d,j) for tag in tags for j in (1,2)]
 M=np.zeros((len(tags)*2,8,160*d+1))
 worst=0.
 for i,n in enumerate(np.arange(20*d,160*d+1,20*d)):
  nodes=cap*.5*(1+np.cos((np.arange(n+1)+.5)*np.pi/(n+1)))
  U,S,Vh=svd(basis(nodes,n),full_matrices=False,check_finite=False)
  keep=S>S[0]*1.e-11
  y=np.array([v@response(nodes[None,:]+x[:,None],n) for x,v in spec])
  C=((y@Vh[keep].T)/S[keep])@U[:,keep].T
  M[:,i,:n+1]=C
  test=cap*.5*(1+np.cos(np.arange(2*n+3)*np.pi/(2*n+2)))
  z=np.array([v@response(test[None,:]+x[:,None],n) for x,v in spec])
  worst=max(worst,float(np.max(abs(C@basis(test,n)-z))))
 print(d,'worst',worst,flush=True)
 assert worst<1.e-7
 return M.reshape(len(tags),2,8,-1),worst
def score(Z,M,d):
 # Input shape cases x 3 x samples. All examples use both nonzero pairs.
 neutral=np.asarray(op[str(d)]['band'])[:,0,:]
 z=Z/Z[:,:,[0]]
 left=z[:,1:]@neutral.T
 right=(z[:,0]@M.reshape(-1,z.shape[-1]).T).reshape(len(z),len(tags),2,8)
 D=np.minimum(np.max(abs(left[:,None]-right),axis=(2,3)),np.max(abs(left[:,None,::-1]-right),axis=(2,3)))
 noise=1.e-7+1.e-6*np.max(np.sum(abs(M),axis=-1)+np.sum(abs(neutral),axis=-1),axis=(1,2))
 ref=tags.index(r['ref']);neg=np.arange(len(tags))!=ref
 def decide(eps):
  high=D+eps;low=D-eps
  t=high[:,ref]<np.minimum(.9*tau,np.min(low[:,neg],axis=1))
  n=np.min(high[:,neg],axis=1)<np.minimum(.9*tau,low[:,ref])
  return (t.astype(int)-n.astype(int)).tolist()
 return dict(target=D[:,ref].tolist(),negative=np.min(D[:,neg],axis=1).tolist(),states=decide(noise),nominal=decide(0),noise=noise.tolist())
def panel(d):
 M,e=make(d)
 V={}
 for tag in tags:
  rows=records(d,tag)
  for k in (.8,1.7,4.6):
   rows[str(k)]=np.array([wave(d,tag,j,12,k) for j in range(3)])
  for k,z in rows.items():
   if k not in ('neutral','spread','width','wrong','mix25'):V.setdefault(k,[]).append(z)
 out={key:score(np.asarray(v),M,d) for key,v in V.items()}
 for key,g in out.items():
  states=np.array(g['states']);j=tags.index(r['ref'])
  print(d,key,states[j],int(np.sum(np.delete(states,j)==1)),int(np.sum(states==0)),flush=True)
 return dict(rows=out,error=e)
if __name__=='__main__':
 Path('results.json').write_text(json.dumps({d:panel(d) for d in (1,2,4,8)}))
