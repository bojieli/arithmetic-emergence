import experiment as e
from experiment import *
from extend import key,logdet
v=np.genfromtxt('tours.tsv',names=True,dtype=None,encoding=None)
for word in v[v['h']==.04]['word']:
 e.base=word*5
 original,visits=table(e.base)
 assert visits==125
 ref=solve(original,.04)[0]
 r=np.genfromtxt('extended.tsv',names=True,dtype=None,encoding=None)
 if abs(ref-solve(b,.04)[0])<1.e-9:
  print(word,'R718');continue
 best=np.inf;sample=None
 for i,w,q,s in edits(4):
  if i>=25:continue
  a,n=table(s);dk=solve(a,.04)[0]-ref
  if dk<best:
   sample=(i,w,q,s);best=dk
 print(word,'tour change',ref-solve(b,.04)[0],'best span4',best,sample[:3] if sample else None)
 if sample:
  a,n=table(sample[3]);print('occupied',n,'dK vs R718',solve(a,.04)[0]-solve(b,.04)[0])
# test det at smaller h and reversed cells
for h in [.001,.04]:
 a,n=table(next(s for i,w,q,s in edits(4)))
 print('h, det rotational and reversal consistency',h,logdet(a,h)-logdet(np.roll(a,37,axis=0),h),logdet(a,h)-logdet(a[::-1],h))
