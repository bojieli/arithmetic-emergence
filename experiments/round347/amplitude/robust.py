from dual import *
def scaled(X,g):
 a,b=np.split(X,2)
 return np.r_[a,b*g]
def hull(A,B,lo,hi):
 L=scaled(A,lo);U=scaled(A,hi)
 m=A.shape[1]
 C=np.c_[L,-L,U,-U,-B,B]
 E=np.zeros((4,6))
 # target masses at L and U each in ratio 3:1, sum of net masses one
 E[0,:4]=[1,-1,1,-1];E[1,:2]=[1,-3];E[2,2:4]=[1,-3];E[3,4]=1
 E=np.r_[E,[[0,0,0,0,0,1]]]
 E=np.c_[np.repeat(E,m,axis=1),np.zeros(5)]
 C=np.r_[C,-C]
 for tol in (1.e-9,1.e-8,1.e-7):
  ans=linprog(np.r_[np.zeros(6*m),1.],A_ub=np.c_[C,-np.ones(len(C))],b_ub=np.zeros(len(C)),A_eq=E,b_eq=[1,0,0,1.5,.5],method='highs',options={'primal_feasibility_tolerance':tol,'dual_feasibility_tolerance':tol,'time_limit':4.})
  if ans.success:break
 if not ans.success:raise ValueError(ans.message)
 w=-ans.ineqlin.marginals
 w=w[:len(A)]-w[len(A):]
 return w/max(1,np.sum(abs(w))),float(ans.fun)
def val(x):return float(1.5*x.min()-.5*x.max())
def offset(g):return (max(1,.5*abs(g))+1)*rem(.04,c*32+8,2+8*mu*32**2)
def test(A,B,lo=.25,hi=4):
 ids=list(range(0,A.shape[1],13))+[A.shape[1]-1]
 best=-100.
 for i in range(12):
  try:w,obj=hull(A[:,ids],B[:,ids],lo,hi)
  except ValueError:
   if i>0:break
   raise
  u=-w@B;v=val(u)
  m=len(w)//2
  x=w[:m]@A[:m];y=w[m:]@A[m:]
  def score(g):return val(x+g*y)+v-offset(g)
  margin=min(score(lo),score(hi))
  if margin>best:
   best=margin
   def extend(direction):
    a,b=(lo,0.) if direction<0 else (hi,1.e6)
    if score(b)>2e-6:return b
    for _ in range(40):
     mid=.5*(a+b)
     if score(mid)>2.e-6:a=mid
     else:b=mid
    return a
   sol=dict(lower=margin,w=sparse(w),lo=extend(-1),hi=extend(1),offset_weight=float(np.sum(abs(w[m:]))),it=i)
  if margin>7.e-6 or margin>obj-max(2.e-10,.005*margin):break
  for f in (u,x+lo*y,x+hi*y):
   sel=np.argsort(f)
   ids=sorted(set(ids).union(sel[:5],sel[-5:]))
 return sol
if __name__=='__main__':
 k=nodes(2,.04);t=np.arange(65)/2
 R=responses('01234',k,t,False)
 A=pre(scaled(sysmat(R,k,False,False),.5));D={}
 for j,tag in enumerate(tags):
  if tag=='01234':continue
  M=responses(tag,k,t,False)
  for sw in (0,1):
   B=pre(scaled(sysmat(M,k,sw,False),.5))
   D[tag+'/'+str(sw)]=test(A,B)
  if j%3==0:print(j,tag,min(v['lower'] for v in D.values()),flush=True)
 print('below',sum(v['lower']<=2e-6 for v in D.values()),sorted((v['lower'],t) for t,v in D.items())[:5],flush=True)
 Path('robust.json').write_text(json.dumps(D))
