import sys,numpy as np
sys.path.insert(0,'../../round1045/phase')
from phase import *
for q in ['p','l']:
 try:
  def score(n):
   X,_=records(n,q)
   t=np.arange(961)
   c=[components(x)[0] for x in X[:,:,1]]
   return pair(np.array([stat(age(v,c[0],t),t,True) for v in c[1:]]))[:,:3]
  a,b,c=map(score,[998,1006,1018])
  print(q,'odd/even, overlap projection gap',a,b,c)
  print('changes',b-a,c-b,'vs point changes',c-b-np.array([[-1127.721],[-3.882]]))
 except FileNotFoundError:print(q,'pending')
