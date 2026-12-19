from experiment import *
from scipy.linalg import cholesky,solve_triangular
def logdet(a,h):
 if not h:return np.log(np.sum(1/a,0)).sum()/2
 # Cyclic block factorization, anchor layer 0, add a single-site diagonal pin.
 diag=lambda j:np.diag(a[j-1]+a[j])+h*h*M
 A=diag(0);A[0,0]+=1
 B=-np.diag(a[0]);C=diag(1)
 for j in range(1,L-1):
  F=cholesky(C,lower=True)
  if j==1:log=np.log(np.diag(F)).sum()
  else:log+=np.log(np.diag(F)).sum()
  U=solve_triangular(F,B.T,lower=True)
  V=solve_triangular(F,-np.diag(a[j]),lower=True)
  A-=U.T@U
  C=diag(j+1)-V.T@V
  B=-U.T@V
 B-=np.diag(a[-1])
 F=cholesky(np.block([[A,B],[B.T,C]]),lower=True)
 return log+np.log(np.diag(F)).sum()
def key(s):
 return min(s[i:]+s[:i] for i in range(L))
if __name__=='__main__':
 singles={}
 for k in range(4,8):
  p={}
  for i,w,q,s in edits(k):
   ind=key(s)
   if ind not in p:p[ind]=(i,w,q,s)
  print('span',k,'distinct',len(p))
  singles.update(p)
 hs=[0,.02,.04,.08]
 refs=[solve(b,h)[0] for h in hs]
 with open('extended.tsv','w') as f:
  print('start old new offsets h dK residualBound speedStd',file=f)
  for s,(i,w,q,v) in singles.items():
   a,n=table(v)
   speed=np.sqrt(1/(1/a).mean(0))
   for h,ref in zip(hs,refs):
    k,_,bound=solve(a,h)
    print(i,w,q,n,h,k-ref,bound,np.std(speed),file=f)
 t=np.genfromtxt('extended.tsv',names=True,dtype=None,encoding=None)
 for l in range(4,8):
  for h in hs:
   r=t[(t['h']==h)&(np.char.str_len(t['old'])==l)]
   if len(r):
    lo=r[np.argmin(r['dK'])]
    print(l,h,'count',len(r),'winner',lo,'wins',sum(r['dK']<-1e-12),'balanced',sum(r['offsets']==125))
 pick=t[t['h']==.04];v=pick[np.argmin(pick['dK'])]
 selected=[('short14',next(s for i,w,q,s in edits(4) if i==14)),('short20',next(s for i,w,q,s in edits(4) if i!=14 and i<25)),('best04',next(s for i,w,q,s in singles.values() if i==v['start'] and q==v['new'])),('repeatX','X'*125)]
 for h in hs:
  ref=logdet(b,h)
  for lab,s in selected:
   a,n=table(s)
   print('free',h,lab,'dk',solve(a,h)[0]-refs[hs.index(h)],'dF/T',logdet(a,h)-ref)
