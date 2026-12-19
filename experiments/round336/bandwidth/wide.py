from operators import *
from scipy.optimize import linprog
def axis(d,N):
 k=np.arange(N)*2*np.pi/120
 K=K0/d**2
 return k,.16*(K*np.sin(.1*k/d)**2+(1+K0-K)*np.sin(.5*k/d)**2)
def modes(tag,d,x):
 out=[]
 for j in (1,2):
  lam,p=spectrum(tag,d,j)
  u,idx=np.unique(lam.round(15),return_inverse=True)
  q=np.bincount(idx,weights=p);v=q>1.e-15
  lam=u[v];q=q[v]
  C=(x[:,None]+lam).ravel()
  M=basis(C,160*d).reshape(-1,len(x),len(q))@q
  out.append(M)
 return np.stack(out)
def optimize(A,d):
 n,m=A.shape
 # Discard rows which are safely inactive, adding back any violations.
 scale=np.max(abs(A))
 B=A/scale
 mask=np.arange(n)%max(1,n//120)==0
 w=np.zeros(n)
 for it in range(7):
  sub=B[mask]
  C=np.r_[sub,-sub]
  lp=linprog(np.r_[np.zeros(m),1.],A_ub=np.c_[C,-np.ones(len(C))],b_ub=np.zeros(len(C)),A_eq=np.r_[np.ones(m),0][None,:],b_eq=[1.],method='highs-ipm',options={'primal_feasibility_tolerance':1.e-8,'dual_feasibility_tolerance':1.e-8,'ipm_optimality_tolerance':1.e-9,'time_limit':5})
  if not lp.success:
   mask[::max(1,n//100)]=True
   if it>1:break
   continue
  p=np.maximum(0,lp.x[:-1]);p/=p.sum()
  dual=-lp.ineqlin.marginals
  w[mask]=dual[:len(sub)]-dual[len(sub):]
  w/=max(1,np.sum(abs(w)))
  gap=B@p
  misses=abs(gap)>lp.fun+1.e-8
  if not np.any(misses):break
  ids=np.argsort(-abs(gap))[:32]
  mask[ids]=True
  if it>=10:mask[::max(1,n//100)]=True
 upper=float(np.max(abs(A@p)));lower=max(0.,float(np.min(w@A)))
 assert upper+1.e-12>=lower
 k,x=axis(d,m);q=p*p;q[0]*=2
 return dict(upper=upper,lower=lower,gap=upper-lower,peak=float(k[p>1.e-12].max()),curvature=float(p@(k*k)),gradient=float((q@(k*k))/q.sum()),dirichlet=float((q@x)/q.sum()*25*d*d),weights={str(l):float(v) for l,v in enumerate(p) if v>1.e-14},dual={str(l):float(v) for l,v in enumerate(w) if abs(v)>1.e-14})
def study(d):
 ref=r['ref'];N=60*d+1
 k,x=axis(d,N)
 orig=modes(ref,d,x)
 cases={}
 for t in tags:
  if t!='01034':continue
  cuts=[.5,1.,2.]
  if t=='01034':cuts+=[z for z in (3.,5.,8.,12.,20.) if z<np.pi*d]+[np.pi*d]
  m=int(np.sum(k<=max(cuts)+1.e-12))
  M=modes(t,d,x[:m])
  for swap in (0,1):
   arr=(orig[:,:,:m]-M[::(-1 if swap else 1)]).reshape(-1,m)
   for cut in cuts:
    y=int(np.sum(k<=cut+1.e-12))
    record=optimize(arr[:,:y],d)
    cases.setdefault(str(cut),{})[f'{t}/{swap}']=record
  if t=='01034':print('close done',d,flush=True)
 for cut,g in cases.items():
  key=min(g,key=lambda u:g[u]['upper'])
  item=g[key]
  print(d,cut,len(g),key,min(v['lower'] for v in g.values()),item['upper'],'largest gap',max(v['gap'] for v in g.values()),'peak',item['peak'],'cost',item['gradient'],flush=True)
 return cases
if __name__=='__main__':
 data={}
 for d in (1,2,4,8):
  data[d]=study(d)
 Path('wide.json').write_text(json.dumps(data))
