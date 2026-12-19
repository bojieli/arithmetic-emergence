def standing(trace,g):
 eig,U=np.linalg.eigh((4*np.eye(125)-g)/8)
 bands=[np.where(abs(eig-l)<1e-9)[0] for l in np.unique(eig.round(11)) if l>1e-9]
 signal=trace[:,1]-1
 energy=np.sum((signal[:2401]@U)**2,axis=0)
 high,low=sorted(sorted(bands,key=lambda ix:-energy[ix].sum())[:2],key=lambda ix:-eig[ix[0]])
 launch=signal[0]@U[:,high]@U[:,high].T
 x=np.empty(125,dtype=int)
 x[np.argsort(launch)]=np.repeat(np.argsort(np.sin(2*np.pi*np.arange(5)/5)),25)
 edge=g.astype(bool)
 dx=(x[None,:]-x[:,None])%5
 forward=edge&(dx==1)
 same=edge&(dx==0)
 if not ((forward.sum(0)==1).all() and (forward.sum(1)==1).all() and (same.sum(1)==2).all()):return None
 nxt=forward.argmax(1)
 if not np.array_equal(nxt[nxt[nxt[nxt[nxt]]]],np.arange(125)):return None
 idx=np.flatnonzero(x==0)
 G=same[np.ix_(idx,idx)]
 groups=G|(G@G)
 if not ((groups.sum(1)==5).all() and np.array_equal(groups@groups,groups)):return None
 C=np.zeros_like(edge)
 for _ in range(5):
  C[np.ix_(idx,idx)]=groups
  idx=nxt[idx]
 if not np.array_equal(C.astype(float)@g,g@C.astype(float)):return None
 m=np.sqrt([eig[high[0]],eig[low[0]]])
 q=signal@np.exp(2j*np.pi*x/5)/125
 z=q[8:-8]-1j*velocity(q)/m[0]
 r=signal@(C@U[:,low]/5)
 u=r[0]/np.linalg.norm(r[0])
 v=np.array([-147,360,-450,400,-225,72,-10])@r[:7]/30
 w=v-u*(v@u)
 gap=np.linalg.norm(w)/np.linalg.norm(v)
 if gap<.1:return None
 y=(r[8:-8]-1j*velocity(r)/m[1])@(u+1j*w/np.linalg.norm(w))
 return x,C,m,np.column_stack([z,y]),gap
