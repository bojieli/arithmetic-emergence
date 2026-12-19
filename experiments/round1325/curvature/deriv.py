import numpy as np
def derivative(x,n):
 d=np.empty_like(x)
 for i in range(n+1):
  y=(np.arange(n+1)-i)*.5
  w=np.linalg.solve(np.vander(y,increasing=True).T,np.eye(n+1)[1])
  if i<n//2:d[i]=w@x[:n+1]
  elif i>n//2:d[i-n-1]=w@x[-n-1:]
  else:d[i:-i]=np.lib.stride_tricks.sliding_window_view(x,n+1,axis=0)@w
 return d
