import numpy as np
from itertools import combinations
def design(w):
 z=np.stack([[np.load(f'../../round1047/longer/{q}_{w}_{s}.npz')['e'] for s in [1,-1]]for q in ['l','m','p','414']])*1e6
 z=z[:,:,abs(np.arange(z.shape[2])-1820)<=w/2].reshape(4,-1,2)
 a=z[:,:,0]
 b=(z[:,:,1]-a)/.046
 B=b[:,:,None]*np.eye(4)[:,None,:]
 return a,B
def build(w,pair):
 a,B=design(w)
 if pair:
  i,j=np.array(list(combinations(range(4),2))).T
  a=a[i]-a[j];B=B[i]-B[j]
 D=np.column_stack([a.ravel(),B.reshape(-1,4)])
 return D.T@D/len(D)
def scores(M,target):
 v=np.ones((4,1))
 def opt(F):
  return -F@np.linalg.solve(F.T@M[1:,1:]@F,F.T@M[1:,0])
 for name,k in [('raw',np.zeros(4)),('fixed',np.full(4,.046)),('oracle common',opt(v)),('oracle separate',opt(np.eye(4)))]:
  u=np.r_[1,k]
  print(name,k.round(6),'rms',np.round([(u@A@u)**.5 for A in target],3))
for pair in [False,True]:
 a,b=[build(w,pair) for w in [1440,2880]]
 for key,M in [('1440',a),('2880',b),('both',(a+b)/2)]:
  print('pair',pair,'fit',key,'evaluate 1440,2880')
  scores(M,[a,b])
