# Finite-amplitude energy curvature on a physical periodic graph.
import numpy as np
from math import prod
w={j:prod((.2-k)/(j-k) for k in range(-3,4) if j!=k) for j in range(-3,4)}
def shift(u,axis,n):
 if axis==1:
  x=np.arange(5)[:,None,None,None]
  z=np.arange(5)[None,None,None,:]
  return np.take_along_axis(np.roll(u,-n,axis=1),(z+n*x)%5,axis=3)
 return np.roll(u,-n,axis=axis)
def rows(u):
 m=0;g=0
 for ax in range(3):
  m=m+(shift(u,ax,1)-sum(c*shift(u,ax,5*j) for j,c in w.items()))**2
  f=lambda u:u-shift(u,ax,5)
  g=g+f(u)**2/25+(2*u-shift(u,ax,5)-shift(u,ax,-5))**2/300
  v=u
  for j in range(1,7):
   v=f(v)
   if j>=4:m=m+[924/1953125,14784/244140625,60984/6103515625][j-4]*v**2
 return m,g
x,y,z=np.indices((5,5,5))
q=np.cos(2*np.pi*z/5)
# generic gapped superposition independent of W, all frequencies scale alike
for name,u in [('rest',q[:,:,None,:]),('wave',np.broadcast_to(np.cos(2*np.pi*np.arange(400)/400)[None,None,:,None],(5,5,400,5)))]:
 for eps in [.001,.0001]:
  R=[]
  for sign in [1,-1]:
   m,g=rows(sign*eps*u)
   R.append((sign*eps*u,m/8,g))
  def frequency(s,d):
   st=0
   for a,m,g in R:
    t=np.tanh(a+s)
    st+=np.sum(m+np.exp(.5*np.tanh(4*(d-1)*t))*g)
   return np.exp(np.tanh(s))*np.sqrt(st/(2*eps**2*np.sum(u*u)))
  for d in [-1,0,1,2,3]:
   h=.0001
   rate=(np.log(frequency(h,d))-np.log(frequency(-h,d)))/(2*h)
   print(name,eps,d,frequency(0,d),rate)
   assert abs(rate-(1 if name=='rest' else d))<5e-5
