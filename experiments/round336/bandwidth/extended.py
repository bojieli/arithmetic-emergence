from solve import *
def run(d):
 k,x=axis(d,60*d+1)
 ref=r['ref'];tag='01034'
 ori=modes(ref,d,x);neg=modes(tag,d,x)
 out={}
 for cut in [z for z in (3.,5.,8.,12.,20.) if z<np.pi*d]+[np.pi*d]:
  length=sum(k<=cut+1.e-12)
  g={}
  for swap in (0,1):
   D=(ori-neg[::(-1 if swap else 1)]).reshape(-1,len(x))[:,:length]
   # Fit a bounded support and verify every output row. A dual supported on the active rows can be checked on all columns.
   best=None;dual=None
   for m in (28,44):
    for band in (0.,.3):
     idx=np.unique(np.round(np.linspace(band*(length-1),length-1,m)).astype(int))
     A=D[:,idx];n,l=A.shape
     scale=np.max(abs(A))
     B=A/scale
     rows=np.unique(np.r_[np.arange(0,n,max(1,n//160)),np.arange(12),np.arange(n//2,n//2+12)])
     for it in range(10):
      sub=B[rows]; C=np.r_[sub,-sub]
      z=linprog(np.r_[np.zeros(l),1.],A_ub=np.c_[C,-np.ones(len(C))],b_ub=np.zeros(len(C)),A_eq=np.r_[np.ones(l),0][None,:],b_eq=[1.],method='highs-ds',options={'time_limit':.3,'primal_feasibility_tolerance':1e-8,'dual_feasibility_tolerance':1e-8})
      if not z.success:break
      p=np.zeros(length);p[idx]=np.maximum(0,z.x[:-1]);p/=p.sum()
      w=np.zeros(n)
      signs=-z.ineqlin.marginals;w[rows]=signs[:len(rows)]-signs[len(rows):];w/=max(1,np.sum(abs(w)))
      diff=D@p
      lo=max(0.,float(np.min(w@D)));hi=float(max(abs(diff)))
      if not best or hi<best[0]:best=(hi,p)
      if not dual or lo>dual[0]:dual=(lo,w)
      if hi<=scale*(z.fun+1.e-7):break
      rows=np.unique(np.r_[rows,np.argsort(-abs(diff))[:30]])
   assert best is not None
   upper,p=best;lower,w=dual
   q=p*p;q[0]*=2
   g[f'{tag}/{swap}']=dict(upper=upper,lower=lower,gap=upper-lower,peak=float(k[:length][p>1.e-12].max()),curvature=float(p@(k[:length]**2)),gradient=float(q@(k[:length]**2)/q.sum()),dirichlet=float(q@x[:length]/q.sum()*25*d*d),weights={str(l):float(v) for l,v in enumerate(p) if v>1.e-14},dual={str(l):float(v) for l,v in enumerate(w) if abs(v)>1.e-14})
  out[str(cut)]=g
  print(d,cut,min(v['upper'] for v in g.values()),flush=True)
 return out
if __name__=='__main__':Path('wide.json').write_text(json.dumps({d:run(d) for d in (1,2,4,8)}))
