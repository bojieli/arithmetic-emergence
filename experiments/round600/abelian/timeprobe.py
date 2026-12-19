from bands import *
def design(e,t):
 a=e[1];z=e[1:];phi=np.cos(t[:,None]*np.sqrt(z))
 return -(2*a+z)/20*((1-phi)/z+(np.cos(2*np.sqrt(a)*t[:,None])-phi)/(z-4*a))
def run(nw):
 M,C=make(nw)
 e,_=kernels(M);e[0]=0
 t=np.arange(1,241)
 H=design(e,t)
 weight=np.linalg.pinv(H)[1]
 print('N, design condition, readout gain, residual',len(M),np.linalg.cond(H),np.linalg.norm(weight),abs(weight@H-np.eye(len(e)-1)[1]).max())
 if nw>1:return
 for name,L in [('native',M),('Abelian',C)]:
  u=kernels(L)[1][1]/np.sqrt(10)
  eps=np.array([.002,.001,.0005,.00025,-.002,-.001,-.0005,-.00025])
  for r in (8,16,32):
   h=1/r
   def f(x):
    return -x*(x*x@L)/2
   x=1+eps[:,None]*u;y=np.zeros_like(x)
   values=[]
   for i in range(240*r):
    a=f(x)
    b=f(x+h*y/2)
    c=f(x+h*y/2+h*h*a/4)
    d=f(x+h*y+h*h*b/2)
    x+=h*y+h*h*(a+b+c)/6
    y+=h*(a+2*b+2*c+d)/6
    if i%r==r-1:values.append(x[:,0].copy())
   R=np.array(values)
   zero=-e[1]*(t*t/2+(1-np.cos(2*np.sqrt(e[1])*t))/(4*e[1]))*10/10
   # zero coefficient Hessian=2a T/10, O(eps²) acceleration=−a T/10 cos²; symmetrize by sum
   out=weight@((R[:,:4]+R[:,4:]-2)/eps[:4]**2-zero[:,None])
   print(name,r,out,'Richardson', (4*out[1:]-out[:-1])/3)
for nw in [1,5]:run(nw)
