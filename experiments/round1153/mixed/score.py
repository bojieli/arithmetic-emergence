import numpy as np
from pathlib import Path
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
def get(u,b,d,t=.05):
 y=np.fromfile('data/'+'_'.join(map(str,[u,b,d,t]))).reshape(-1,4)
 x,J,S,T=y.T
 assert len(x)==round(100/t)+1 and np.max(abs(J-T))<1e-11
 r=(3+np.sqrt(5))/2-u*np.sqrt(5);n=m*np.sqrt(r)
 fac=m*m*.009208151015845567/(2*d)*(2/3)**1.5/(m+2*n*b*b)
 def pred(freq,coeff):return fac*coeff*(1-np.cos(freq*(x+t/2)))/freq
 p=pred(m+2*n,5*(r+.5)*b*b);q=pred(2*m-n,2.5*(1+r/2)*b)
 return np.array([max(abs(z)) for z in [J,J-1.25*S,p,q,J-p,J-1.25*S-q,J-S,S/2]])
if __name__=='__main__':
 for u in [0,1]:
  for b in [0,.01,.1,.5,1]:
   v=np.array([get(u,b,2**j) for j in range(9)])
   print(u,b,'maxima ppm J,alternative, predictions, errors, first,second')
   print('A',np.round(v[0]*1e6,6))
   print('A/256',np.round(v[-1]*1e6,9))
   print('ratios',v[-2,:2]/v[-1,:2])
   if b in [.1,1]:
    for j in [0,8]:
     print('dtcheck',j,get(u,b,2**j,.025)[:2]/v[j,:2])
