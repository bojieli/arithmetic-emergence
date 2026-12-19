from signed import *
def responses(tag,k,t,neutral):
 out=values(tag,k,t)
 if neutral:
  l,p=spec(tag,0)
  omega=np.sqrt((c*k[:,None])**2+l).ravel()
  X=np.cos(np.outer(t,omega)).reshape(len(t),len(k),len(p))@p
  out=np.concatenate((out,X[None]))
 return out
def sysmat(M,k,sw=False,neutral=True):
 return both(M[[1,0] if sw else [0,1]].reshape(-1,len(k)) if not neutral else M[[1,0,2] if sw else [0,1,2]].reshape(-1,len(k)),k,2)
def pairlp(A,B,V):
 nr,m=A.shape
 a=(V+1)/2;b=(V-1)/2
 C=np.c_[A,-B];rhs=[a,a]
 if b>0:C=np.c_[C,-C];rhs.extend([b,b])
 C=np.r_[C,-C];U=np.c_[C,-np.ones(len(C))]
 E=np.zeros((len(rhs),len(rhs)*m+1));E[:,:-1]=np.repeat(np.eye(len(rhs)),m,axis=1)
 for tol in (1e-9,1e-8,1e-7):
  ans=linprog(np.r_[np.zeros(C.shape[1]),1.],A_ub=U,b_ub=np.zeros(len(C)),A_eq=E,b_eq=rhs,method='highs',options={'primal_feasibility_tolerance':tol,'dual_feasibility_tolerance':tol,'time_limit':4.})
  if ans.success:break
 if not ans.success:raise ValueError(ans.message)
 X=np.maximum(0,ans.x[:-1].reshape(-1,m));X*=np.array(rhs)[:,None]/X.sum(axis=1,keepdims=True)
 P=X[:2] if b==0 else X[:2]-X[2:]
 w=-ans.ineqlin.marginals;w=w[:nr]-w[nr:]
 return P,w/max(1,np.sum(abs(w)))
def pre(A):return (A.reshape(len(A),-1,n+1)@inv.T).reshape(len(A),-1)
def certify2(A,B,V):
 ids=list(range(0,A.shape[1],13))+[A.shape[1]-1]
 best=-100.
 for i in range(10):
  try:(p,q),w=pairlp(A[:,ids],B[:,ids],V)
  except ValueError:
   if i>0:break
   raise
  g=w@A;u=-w@B
  val=float(((V+1)*(min(g)+min(u))-(V-1)*(max(g)+max(u)))/2)
  if val>best:best=val;sol=sparse(w)
  if val>3e-6 or val>np.max(abs(A[:,ids]@p-B[:,ids]@q))-max(2.e-10,0.005*val):break
  for f in (g,u):
   sel=np.argsort(f)
   ids=sorted(set(ids).union(sel[:6],sel[-6:] if V>1 else []))
 return dict(lower=best-V*rem(.04,c*32+8,2+8*mu*32**2),w=sol,it=i)
if __name__=='__main__':
 k=nodes(2,.04);t=np.arange(65)/2
 R=responses('01234',k,t,True)
 AR=[pre(sysmat(R,k,False,b)) for b in (0,1)]
 D={str(neutral)+'/'+str(V):{} for neutral in (0,1) for V in (1,2)}
 for j,tag in enumerate(tags):
  if tag=='01234':continue
  M=responses(tag,k,t,True)
  for sw in (0,1):
   for neutral in (0,1):
    B=pre(sysmat(M,k,sw,neutral))
    for V in (1,2):
     key=str(neutral)+'/'+str(V)
     D[key][tag+'/'+str(sw)]=certify2(AR[neutral],B,V)
  if j%3==0:print(j,tag,flush=True)
 for key,G in D.items():
  print(key,'below',sum(v['lower']<=2e-6 for v in G.values()),sorted((v['lower'],t) for t,v in G.items())[:3],flush=True)
 Path('dual.json').write_text(json.dumps(D))
