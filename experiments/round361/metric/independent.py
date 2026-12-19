import numpy as np
from scipy.fft import dct
from scipy.linalg import solve_banded
from itertools import product
from metric import ax,matrix

def equilibrium(x,b,g):
 Q=g*x-b*(g*x)**2/2
 for _ in range(6):
  T=np.tanh(Q);t=1-T*T
  u=Q[:-1]-Q[1:]
  E=np.exp(b*(T[:-1]+T[1:]))
  force=E[:-1]*(-u[:-1]+.5*b*t[1:-1]*u[:-1]**2)+E[1:]*(u[1:]+.5*b*t[1:-1]*u[1:]**2)
  if max(abs(force))<1e-17:break
  diag=E[:-1]+E[1:]
  step=solve_banded((1,1),np.array([np.r_[0.,-E[1:-1]],diag,np.r_[-E[1:-1],0.]]),force)
  Q[1:-1]-=step
 T=np.tanh(Q);t=1-T*T;t2=-2*T*t;u=Q[:-1]-Q[1:]
 E=np.exp(b*(T[:-1]+T[1:]))
 force=E[:-1]*(-u[:-1]+.5*b*t[1:-1]*u[:-1]**2)+E[1:]*(u[1:]+.5*b*t[1:-1]*u[1:]**2)
 left=E*(1+2*b*t[:-1]*u+.5*(b*t2[:-1]+b*b*t[:-1]**2)*u**2)
 right=E*(1-2*b*t[1:]*u+.5*(b*t2[1:]+b*b*t[1:]**2)*u**2)
 cross=E*(-1+b*(t[1:]-t[:-1])*u+.5*b*b*t[1:]*t[:-1]*u**2)
 return T,left,right,cross,max(abs(force))

def compute(r,i,direction,width,g,a,b,n):
 K=int(7*width)+600
 x=np.arange(-K,K+1);xx=x[1:-1]
 T,left,right,cross,res=equilibrium(x,b,g)
 C=np.exp(a*T)
 h,v=np.linalg.eigh(matrix(r,0)[0].real)
 cap=np.exp(-.25*(xx/width)**2)
 if direction=='X':
  V=2-2*np.cos(2*np.pi*r*(xx%5)/5)
  cap*=v[xx%5,i]
 else:V=np.full_like(xx,h[i],dtype=float)
 V*=np.exp(2*b*T[1:-1])
 diagonal=(right[:-1]+left[1:]+V)*C[1:-1]**2
 side=cross[1:-1]*C[1:-2]*C[2:-1]
 top=max(diagonal)+2*max(abs(side))+.01
 # Approximate cos(t√H), sin(t√H)/√H as functions of 2H/top−1
 ts=np.array([80.,160.,320.])
 z=np.sqrt((1+np.cos(np.pi*(np.arange(n)+.5)/n))*top/2)
 co=dct(np.vstack((np.cos(ts[:,None]*z),np.sin(ts[:,None]*z)/z)),type=2)/n
 co[:,0]*=.5
 cap/=np.linalg.norm(cap)
 d=2*diagonal/top-1;w=2*side/top
 def op(q):
  out=d*q
  out[:-1]+=w*q[1:];out[1:]+=w*q[:-1]
  return out
 # Simultaneous Chebyshev propagation via BLAS
 series=np.empty((n,len(cap)));series[0]=cap;series[1]=op(cap)
 for k in range(2,n):series[k]=2*op(series[k-1])-series[k-2]
 values=co@series
 p=values[:3]
 q=np.pad(values[3:],((0,0),(1,1)))*C
 ev=p*p+V*q[:,1:-1]**2
 es=left*q[:,:-1]**2+right*q[:,1:]**2+2*cross*q[:,:-1]*q[:,1:]
 en=ev.sum(axis=1)+es.sum(axis=1)
 mid=(ev@xx+es@(x[:-1]+.5))/en
 actual=(a+b)*np.exp(2*(a+b)*T[K])*(T[K+1]-T[K-1])/(2*g)
 prediction=actual*(ax(r,i) if direction=='X' else 1.)
 return np.r_[prediction,-2*(mid-xx@(cap*cap))/(g*ts*ts),max(abs(en-1)),res]
params=[(1,0,40,5e-6),(1,0,80,5e-6),(1,0,160,5e-6),(1,0,160,1e-5),(0,1,160,5e-6),(1,1,160,5e-6),(1,-1,160,5e-6)]
with open('continuous.txt','w') as f:
 for r,i,dr in product([1,2],[0,1],['X','W']):
  for a,b,w,g in params:
   x,y=[compute(r,i,dr,w,g,a,b,n) for n in (1024,2048)]
   print(r,i,dr,a,b,w,g,*y,max(abs(x[1:4]-y[1:4])),file=f,flush=True)
