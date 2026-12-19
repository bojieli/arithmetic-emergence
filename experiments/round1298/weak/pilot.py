import numpy as np,glob
a=np.memmap(sorted(glob.glob('*_60.raw'))[-1],dtype='<f8',mode='r',shape=(9601,5,384))
g=np.zeros((125,125),bool)
for i in range(125):
 y,x,k=i//25,i//5%5,i%5
 for j in [25*y+5*((x+1)%5)+k,25*((y+1)%5)+5*x+(k+x)%5]:
  g[i,j]=g[j,i]=True
for i in [0,1,2,3]:
 X=a[:,i,9:].reshape(-1,3,125)+np.random.default_rng(i).uniform(-1e-6,1e-6,(9601,3,125))
 for m in [2,6,10]:
  c=X[:,1]
  t=np.arange(-m,m+1)/m
  w=(1-t*t)**6
  dd=12*(1-t*t)**4*(11*t*t-1)/(m*.5)**2
  dd-=w*dd.sum()/w.sum()
  def avg(y,w=w):return np.lib.stride_tricks.sliding_window_view(y,len(w),axis=0)@w
  from math import comb
  q=c[8:-8];acc=np.zeros_like(q)
  for k in range(1,9):
   acc+=(-1)**(k+1)*8*comb(16,8+k)/(k*k*comb(16,8))*(c[8+k:len(c)-8+k]-q+(c[8-k:len(c)-8-k]-q))
  U=avg(q*q-1);Y=4*U+16*avg(acc/q);Z=16*avg((1.1*X[8:-8,2]+.9*X[8:-8,0]-2*q)/q)
  l,s,r=np.linalg.svd(U,full_matrices=False)
  for cutoff in [3e-6,1e-5,3e-5]:
   keep=s>cutoff*s[0]
   def fit(y):return (r.T*(keep/s))@(l.T@y)
   b,d=fit(Y),fit(Z)
   v=Z-U@d
   B=((Y-U@b)*v).sum(0)/(v*v).sum(0)
   adj=b-B*d
   np.fill_diagonal(adj,-np.inf)
   gap=np.where(g,adj,np.inf).min(0)-np.where(g,-np.inf,adj).max(0)
   print(i,m,cutoff,keep.sum(),(gap>0).sum(),round(gap.min(),3))
