import sys,numpy as np
sys.path.insert(0,'../../round1045/phase')
from phase import *
folders[1056]='screen';long.append(1056)
for q in ['m']:
 try:
  def score(n):
   X,_=records(n,q)
   t=np.arange(961)
   c=[components(x)[0] for x in X[:,:,1]]
   return pair(np.array([stat(age(v,c[0],t),t,True) for v in c[1:]]))[:,:3]
  a,b=map(score,[998,1056])
  d=b-a
  print(a,b,d,'passes',abs(d[1,:2]/2947.7-1)<.05,abs(d[0,2])<100,abs(d[0,:2]/1127.721-1)<.2)
  sys.path.insert(0,'../../round1006/screenreturn')
  from paired import measure
  for vol in (False,True):measure(q,1,vol,True)
 except FileNotFoundError:print(q,'pending')
