from helpers import *
from helpers import eq
def estimate(s):
 o=np.zeros((2,20));factor=1.
 for i in range(9):
  R,J=eq(s,o,factor)
  step,_,rank,q=np.linalg.lstsq(J,-R,rcond=1e-10)
  o[0,1:]+=step[:19];o[1]+=step[19:39];factor+=step[39]
  if max(abs(step))<1e-9:break
 return o,factor,rank,q[0]/q[-1]
for kind in ['mixed','wave']:
 for grad in [.64,1.]:
  seq=trajectory(kind,.00625,grad)
  for sigma in [0.,1e-5]:
   errors=[];coeff=[]
   for i in range(4):
    s,truth=gen(seq,i,sigma,.003)
    est,f,rank,cond=estimate(s)
    errors.append(abs(est-truth))
    coeff.append(f)
   print(kind,grad,sigma,rank,round(cond,3),np.percentile(errors,95,axis=(0,2)),np.round(coeff,8),max(abs(np.array(coeff)/grad-1)),flush=True)
  del seq
