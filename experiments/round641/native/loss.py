from pathlib import Path
import numpy as np
from scipy.optimize import brentq
probes=['1_0.0','0_0.78765','0_0.78872','0_0.44869','1_0.39459','1_0.406','0_0.39459','0_0.034']
def test(dt,e,g):
 pts=[]
 for i,mode in enumerate(probes[1:],2):
  a=np.load('mixed_1_'+str(dt)+'_'+mode+'.npz')
  c=abs(a['coeff'][e]);power=np.sum(a['power'])*c*c
  gamma=a['z'].real*g
  pts.append([power,gamma])
 pts=np.array(pts)
 def loss(t):return pts[:,0]*np.expm1(2*pts[:,1]*t)/(2*pts[:,1])/18.038
 for level in [.0001,.001,.01,.1]:
  t=brentq(lambda x:loss(x).sum()-level,0,5e6)
  print(dt,e,g,level,round(t),np.round(loss(t)/level,4))
if __name__=='__main__':
 for dt in [.05,.1]:
  for e in [0,1,2]:
   for g in [1,1.00361]:test(dt,e,g)
