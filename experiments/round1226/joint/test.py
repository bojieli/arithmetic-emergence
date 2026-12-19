import numpy as np,sys,csv
sys.path.insert(0,'../../round1204/probe')
from probe import G,M,V,t,b,weights,powers,infer,n
h=.25;F=1+2/h**4
rng=np.random.default_rng(1226)
perms=[rng.permutation(n) for i in range(4)]
jitter=rng.uniform(-1,1,(4,20,4,4,n))
idx=V[:,0]*5+V[:,2]
assert np.array_equal(idx[G[0]],(V[:,0]+1)%5*5+V[:,2])
assert np.array_equal(idx[G[2]],V[:,0]*5+(V[:,2]+V[:,0])%5)
def rhs(s):
 x,v,z,p=s
 g=(np.roll(x,-1,axis=2)-x)/h
 def D(x):return (x[...,G[[0,2]]]-x[...,None,:])/np.sqrt(8)
 def adj(w):return (w[...,0,G[1]]+w[...,1,G[3]]-w.sum(-2))/np.sqrt(8)
 y=z+.5*D(g*g)
 S=g*(.95+adj(y))
 return v,(S-np.roll(S,1,axis=2))/h-.5*x*adj(D(x*x)),.8/h*p,-.8/h*y
def advance(state,dt):
 def shift(f,factor):return tuple(x+dt*factor*y for x,y in zip(state,f))
 a=rhs(state);c=rhs(shift(a,.5));d=rhs(shift(c,.5));e=rhs(shift(d,1))
 return tuple(x+dt*(k+2*l+2*m+p)/6 for x,k,l,m,p in zip(state,a,c,d,e))
def obs(patch,perm,d,amp,count=8):
 v=patch[:,idx,:]
 x=np.broadcast_to(1+v[:,:,0],(4,4,len(v),n)).copy()
 x[:,:,36]+=(amp*t[:,None,None]*b)[:,:,np.argsort(perm)]
 s=x,np.broadcast_to(v[:,:,1],x.shape),v[:,:,2:4].transpose(0,2,1),v[:,:,4:6].transpose(0,2,1)
 for _ in range(count):s=advance(s,d/count)
 return s[0][:,:,36,:][:,:,perm]
def spec(A):
 val,U=np.linalg.eigh((4*np.eye(n)-A)/8)
 L=U[:,np.isclose(val,val[1],rtol=0,atol=1e-9)]
 bins=np.sort(L[0]@L.T*n/L.shape[1])
 return L.shape[1],bins
rk,ref=spec(4*np.eye(n)-8*M)
assert rk==10 and len(np.unique(np.round(ref,8)))==18
rows=[]
for ratio in (1.25,.8,1):
 for time,patch in zip([128,240],np.load(f'patch_{ratio}.npz')['z']):
  for d in [.0025,.005]:
   for amp in ([1,.25,0] if time==128 and ratio==1.25 else [1]):
    for k,perm in enumerate(perms):
     X=obs(patch,perm,d,amp);norm=2/(F*d*d*(amp or 1)**3)
     truth=4*np.eye(n)-8*M[np.ix_(perm,perm)]
     raw=np.einsum('i,ijk->jk',weights,X*norm)*16*127/b+4*powers
     bias=np.max(abs(raw-powers@truth))
     for noise in [0,1e-10,1e-9,3e-9]:
      exact=fp=trials=0
      for j in jitter[k,:(20 if noise else 1)]:
       A,ok,_=infer((X+noise*j)*norm)
       trials+=1
       if ok:
        if np.array_equal(A,truth):exact+=1
        else:fp+=1
       if ok and not noise:
        rank,vals=spec(A)
        assert rank==10 and max(abs(vals-ref))<1e-9
      rows.append(dict(r=ratio,time=time,d=d,amp=amp,perm=k,noise=noise,trials=trials,exact=exact,fp=fp,bias=bias))
    last=rows[-16:]
    print(ratio,time,d,amp,round(bias,5),*[sum(v['exact'] for v in last[l::4]) for l in range(4)],sum(v['fp'] for v in last),flush=True)
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
