import numpy as np
# Starts and duration. First three reproduce the baseline.
starts=np.array([0,525,1050,60,150,250,350,450,600,700,800,900,990],float)
widths=np.full(len(starts),180.)
freq=[.394591845,.407,.38798,.3894]
# Eliminate two degrees of freedom via the two outer pulses.
B=np.eye(len(starts))[:,1:]
B[:,1]=0
B=np.delete(B,1,axis=1)
B[2]=-starts@B/1050
B[0]=-B.sum(0)
B[:,0]*=-2
n=B.shape[1]
def history(t):
 x=t[:,None]-starts;D=widths;b=2*np.pi/D
 a=np.where((x>0)&(x<D),2/D*np.sin(.5*b*x)**2,0)
 u=np.where(x>0,np.where(x>D,1.,(x-np.sin(b*x)/b)/D),0)
 z=np.where(x>0,np.where(x>D,x-D/2,(.5*x*x+(np.cos(b*x)-1)/(b*b))/D),0)
 return a@B,u@B,z@B
