from generate import *
for k in (.8,1.2):
 z=np.load(f'resp_{k}_44_0.25.npz')['y']
 s=z[:,0];x=.02*(z[:,3]-shift(s))
 for t,T in ((1200,3072),(1200,2400),(1600,3072),(1800,3000)):
  i=np.flatnonzero((s>=t)&(s<=T))
  q=np.array([np.sqrt(np.mean(.25*(x[i]+x[i-j])**2)) for j in range(1441)])
  b=np.flatnonzero(q<1.1*q.min())
  print(k,t,T,q.argmin()/2,q.min(),b.min()/2,b.max()/2)
