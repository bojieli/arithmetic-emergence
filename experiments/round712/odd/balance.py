import numpy as np
for j in range(3):
 for d in (100,180,280):
  a=np.loadtxt(f'{j}_{d}_.05.txt')
  t=a[:,0];L=a[:,1::2];R=a[:,2::2]
  # symmetric fractional gain error ±e/2
  r=(L+R)*.5;y=L-R
  peak=np.max(abs(y[t>=d-6,0]))
  base=np.max(abs(r[t<d-8,0]))
  lim=(1e-7-np.max(abs(y[t<d-8,0])))/base
  print(j,d,'peak',peak,'static mismatch guarantee',lim,'noise margin single reading',.5e-7)
  for eps in (1e-6,1e-5,1e-4,.01):
   z=y+eps*r
   # calibrate relative gain using initial outputs only
   v=L*(1+eps/2);w=R*(1-eps/2)
   q=v[:,:3]-w[:,:3]*(v[0,:3]/w[0,:3])
   print(eps,np.argmax(abs(z[:,0])>1e-7)/10,np.argmax(abs(q[:,0])>1e-7)/10,np.max(abs(q[:,2])))
