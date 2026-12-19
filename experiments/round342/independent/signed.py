from bounds import *
Vs=(1.,1.05,1.2,2.)
def solve(A,V):
 nr,m=A.shape
 a=(V+1)/2;b=(V-1)/2
 if b==0:return lp(A)
 scale=abs(A).max()
 B=A/scale
 C=np.r_[B,-B];U=np.c_[C,-C,-np.ones(len(C))]
 E=np.zeros((2,2*m+1));E[0,:m]=1;E[1,m:2*m]=1
 for tol in (1e-9,1e-8,1e-7):
  ans=linprog(np.r_[np.zeros(2*m),1.],A_ub=U,b_ub=np.zeros(len(C)),A_eq=E,b_eq=[a,b],method='highs',options={'primal_feasibility_tolerance':tol,'dual_feasibility_tolerance':tol,'time_limit':5.})
  if ans.success:break
 if not ans.success:raise ValueError(ans.message)
 x=np.maximum(0,ans.x[:m]);y=np.maximum(0,ans.x[m:-1]);p=a*x/x.sum()-b*y/y.sum()
 w=-ans.ineqlin.marginals
 w=w[:nr]-w[nr:]
 return p,w/max(1,np.sum(abs(w)))
def both(A,k,det):
 return np.r_[A,A*np.cos(8*k)] if det==2 else A
def certify(A,V,det):
 h=.04
 k=nodes(2,h)
 M=both(A,k,det)
 C=(M.reshape(len(M),-1,n+1)@inv.T).reshape(len(M),-1)
 ids=list(range(0,len(k),13))+[len(k)-1]
 best=-100.
 for i in range(9):
  try:p,w=solve(C[:,ids],V)
  except ValueError:
   if i>0:break
   raise
  g=w@C
  val=float(((V+1)*np.min(g)-(V-1)*np.max(g))/2)
  if val>best:best=val;sol=sparse(w)
  if val>2.5e-6 or val>np.max(abs(C[:,ids]@p))-max(2.e-10,0.005*val):break
  sel=np.argsort(g)
  ids=sorted(set(ids).union(sel[:8],sel[-8:] if V>1 else []))
 return dict(lower=best-V*rem(h,c*32+8*(det-1),2+8*mu*32**2),w=sol,it=i)
if __name__=='__main__':
 k=nodes(2,.04);t=np.arange(1,65)/2
 R=values(r['ref'],k,t)
 D={str(det)+'/'+str(V):{} for det in (1,2) for V in Vs}
 for j,tag in enumerate(tags):
  if tag==r['ref']:continue
  M=values(tag,k,t)
  for sw in (0,1):
   A=(R-M[::(-1 if sw else 1)]).reshape(-1,len(k))
   for det in (1,2):
    for V in Vs:
     key=str(det)+'/'+str(V)
     D[key][tag+'/'+str(sw)]=certify(A,V,det)
  if j%4==0:print(j,tag,flush=True)
 for key,G in D.items():
  print(key,'below',sum(v['lower']<=2e-6 for v in G.values()),sorted((v['lower'],t) for t,v in G.items())[:3],flush=True)
 Path('signed.json').write_text(json.dumps(D))
