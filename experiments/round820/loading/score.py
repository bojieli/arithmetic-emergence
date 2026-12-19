import sys
sys.path.insert(0,'../../round816/selection')
from experiment import *
def load(tag):
 z=np.load('../../round494/moving/'+tag+'.npz')
 B=z['B']
 assert abs(B[1:-1]-np.gradient(z['A'],.02,axis=0)[1:-1]).max()<1e-8
 r=.02*np.arange(len(B))
 x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
 lookup=np.searchsorted(i[i<=opp],np.minimum(i,opp))
 # Integral of r² times time averaged squared derivative. Omit common angular and scale factors.
 w=B[:,0]**2+2*(B[:,1:]**2).sum(1)
 u=.02*(r**2)@(w*np.r_[np.ones(len(r)-1),.5][:,None])
 # Static monopole continuation B=-A(R)*R/r².
 u+=r[-1]*z['A'][-1,0].mean()**2
 u=np.repeat(u[lookup],5)
 return u/u.sum()
entries=[]
for k in range(4,8):
 for i,x,y,word in edits(k):
  # A cyclically rotated word starts at offset q_i, not the identity.
  offsets,end=c.seq(word)
  q=c.a[i]
  ix=[c.I[c.mul(v,q)] for v in offsets]
  assert all(ix[j]==c.I[c.a[(j+i)%L]] for j in [0,*range(k,L)])
  z=1/c.b[P[ix]]
  entries.append((k,i,x,y,1/z.mean(0)))
assert len(entries)==1470
K=np.stack([row[-1] for row in entries])
k0=1/np.mean(1/c.b)
D=K/k0-1
assert D.mean(1).min()>0
print('uniform min max',D.mean(1).min(),D.mean(1).max())
for tag in ['weak','mixed','pure']:
 u=load(tag);E=D@u[P].T
 assert np.max(abs(E.mean(1)-D.mean(1)))<1e-14
 idx=np.argmin(E[:,0]);a,j=np.unravel_index(E.argmin(),E.shape)
 print(tag,'range weight',u.min(),u.max(),'negative identity',sum(E[:,0]<0),'best',entries[idx][:4],E[idx,0],'worst',E[:,0].max())
 print('translations with downhill move',sum(E.min(0)<0),'min max number',min((E<0).sum(0)),max((E<0).sum(0)),'best',entries[a][:4],c.G[j],E[a,j])
 np.savetxt(tag+'.csv',E,delimiter=',')
with open('edits.tsv','w') as f:
 for row in entries:print(*row[:4],file=f)
from collections import Counter
assert all(z==5 for z in Counter((k,i%25,x,y) for k,i,x,y,_ in entries).values())
for tag in ['weak','mixed','pure']:
 E=np.loadtxt(tag+'.csv',delimiter=',')
 R=E.reshape(1470,25,5)
 # center translations rotate phases only
 assert np.ptp(R,axis=2).max()<1e-13
 assert np.unique(np.round(E,12),axis=0).shape[0]<=294
 E=R[:,:,0].reshape(1470,25)
 r=E/D.mean(1)[:,None]
 print(tag,'uniform component threshold',max(0,-r.min()/(1-r.min())),'distinct costs',np.unique(np.round(E,12),axis=0).shape[0])
 # equal-weight population of independent orientations. Each profile held fixed and separated.
 rng=np.random.default_rng(820)
 for n in [1,2,4,8,16,32,64]:
  m=rng.multinomial(n,np.ones(25)/25,4096)
  delta=np.unique(np.round(E,13),axis=0)@m.T/n
  print(tag,n,'negative count of 4096',sum(delta.min(0)<-1e-12),'worst',delta.min())
