from choose import *
import numpy as np
P=json.loads(Path('matrices.json').read_text())
tau=json.loads(Path('design.json').read_text())['threshold']
A=np.array(P['A']);B=np.array(P['B']);H=A-B
eq=lambda x:np.asarray(x)
def evaluate(Z):
 scales=np.max(abs(Z[:,1:129,:]),axis=1)
 unmasked=(scales>=.2*scales.max(axis=1,keepdims=True))&(scales>=1.e-10)
 peaks=np.maximum(scales[...,None],1.e-10)
 Y=(H@Z).transpose(0,2,1)/peaks
 W=(B@Z).transpose(0,2,1)
 M=np.stack([.5*(np.roll(W,k,axis=1)+np.roll(W,-k,axis=1))/peaks for k in (1,2)],axis=-1)
 U,s,V=np.linalg.svd(M[:,:,:4,:],full_matrices=False)
 x=np.einsum('...ji,...j->...i',V,np.einsum('...ji,...j->...i',U,Y[...,:4])/np.maximum(s,1.e-12))
 E=np.max(abs(Y[...,4:]-np.einsum('...ij,...j->...i',M[:,:,4:,:],x)),axis=-1)
 known=(s[...,1]>=1.e-4)
 accept=(E<=.9*tau)&known
 reject=(E>=1.1*tau)&known
 hits=accept&unmasked
 state=np.where(hits.any(axis=1),1,np.where((reject|~unmasked).all(axis=1)&unmasked.any(axis=1),-1,0))
 center=np.where(accept[:,3],1,np.where(reject[:,3],-1,0))
 indices=np.arange(len(Z)).reshape(len(tags),2,3,4)
 return state.reshape(indices.shape),center.reshape(indices.shape),hits.reshape(indices.shape+(5,)),E.reshape(indices.shape+(5,)),s[...,1].reshape(indices.shape+(5,))
if __name__=='__main__':
 X=np.fromfile('micro.bin',dtype='<f8').reshape(len(tags),2,3,4,257,5)
 assert np.all(np.isfinite(X)) and np.max(abs(X[:,:,:,:,0,4]-np.array([0.,.05,.25,.5])))<1.e-14
 eta=.968+.008*np.log(84.79318771573914)
 for j,d in enumerate((24,48)):
  X[:,j]/=np.where(np.isin(np.arange(257)*(d*5//8)%4,[1,2]),eta,1)[:,None]
 ref=tags.index(r['ref'])
 result={}
 for ig,G in enumerate((np.ones(5),np.array([.43,.85,1.55,.93,.81]))):
  x=X.reshape(-1,257,5)*G
  for ino,u in enumerate([0,1.e-5,1.e-4,1.e-3,1.e-2]):
   for k in range(1 if not u else 4):
    rng=np.random.default_rng(324000+100*ig+10*ino+k)
    v=x if not u else x+rng.uniform(-u,u,x.shape)
    s,c,h,E,minval=evaluate(v)
    packed=[]
    for j,d in enumerate((24,48)):
     for a,amp in enumerate((.03,-.03,.1)):
      for m,mix in enumerate((0.,.05,.25,.5)):
       ids=(slice(None),j,a,m)
       p=s[ids];q=c[ids];z=h[ids]
       def counts(arr):
        neg=np.delete(arr,ref)
        return [int(arr[ref]),int(sum(neg==1)),int(sum(neg==0)),int(sum(neg==-1))]
       packed.append(dict(d=d,amp=amp,h=mix,blind=counts(p),center=counts(q),target=np.flatnonzero(z[ref]).tolist(),target_error=float(E[ids][ref,3]),target_sv=float(minval[ids][ref,3]),wrong=int(sum((p==1)&~z[:,3])),multiple=int(sum(z.sum(axis=1)>1)),false=[tags[idx] for idx in np.flatnonzero(p==1) if idx!=ref]))
    result[f'{ig}/{ino}/{k}']=packed
  print('gains',ig,'done',flush=True)
 Path('scores.json').write_text(json.dumps(result))
