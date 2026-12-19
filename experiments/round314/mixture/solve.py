from grid import *
from scipy.optimize import linprog
def lp(c,**kwargs):
 return linprog(c,method='highs',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9},**kwargs)
def sep(p,n):
 B=np.concatenate((p,-n))
 N,m=B.shape
 z=lp(np.r_[np.zeros(2*m),-1.],A_ub=np.r_[np.c_[-B,B,np.ones(N)],np.r_[np.ones(2*m),0.][None,:]],b_ub=np.r_[np.zeros(N),1.])
 assert z.success,z.message
 w=z.x[:m]-z.x[m:2*m]
 gap=float(np.min(B@w))
 assert abs(-z.fun-gap)<1.e-7
 return dict(w=w.tolist(),gap=gap,l1=float(np.abs(w).sum()))
def witness(p,n,indices,equal=False):
 p=p[indices];n=n[indices]
 N,m=p.shape
 a=np.r_[np.ones(N),np.zeros(N)]
 b=1-a
 lhs=np.c_[p.T,-n.T]
 A=np.r_[lhs,a[None,:]]
 y=np.r_[np.zeros(m),1]
 if equal:A=np.r_[A,b[None,:]];y=np.r_[y,1]
 sol=lp(np.ones(2*N),A_eq=A,b_eq=y)
 if not sol.success:return None
 left=sol.x[:N];right=sol.x[N:];gain=float(right.sum())
 err=float(np.max(abs(left@p-right@n)))
 assert gain>0 and min(sol.x)>-1.e-10 and err<1.e-8
 def pack(x):
  return {str(i):float(v) for i,v in zip(indices,x) if v!=0}
 return dict(positive=pack(left),negative=pack(right/gain),gain=gain,error=err)
def run():
 ref=r['ref'];p=grid(ref)[-1]
 ranks={}
 rows={}
 first=float(np.max(p[:,0]))
 for tag in tags:
  if tag==ref:continue
  n=grid(tag)[-1]
  first=max(first,float(np.max(n[:,0])))
  row=sep(p,n)
  if row['gap']<1.e-8:
   row['witness']=witness(p,n,np.arange(len(u)))
   row['equal']=witness(p,n,np.arange(len(u)),True)
  rows[tag]=row
  for m in range(2,8):
   if m in ranks and ranks[m].get('equal'):continue
   indices=np.arange(0,len(u),16)
   z=witness(p[:,:m],n[:,:m],indices)
   if z:
    eq=witness(p[:,:m],n[:,:m],indices,True)
    if m not in ranks or eq:ranks[m]=dict(tag=tag,witness=z,equal=eq)
  if len(rows)%10==0:print(len(rows),len(ranks),flush=True)
 print('first',first,'E',E)
 print('gaps',sorted((x['gap'],t) for t,x in rows.items())[:8])
 print('witness',[(k,bool(x.get('witness')),bool(x.get('equal'))) for k,x in rows.items() if x['gap']<1.e-8])
 print('rank',[(k,x['tag'],bool(x['equal'])) for k,x in ranks.items()])
 Path('solutions.json').write_text(json.dumps(dict(E=E,first=first,rows=rows,ranks=ranks),indent=1))
if __name__=='__main__':run()
