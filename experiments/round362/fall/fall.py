import numpy as np
import ctypes as ct
from scipy.fft import dct
from itertools import product
from fractions import Fraction as F
from math import prod
P=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
I=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
series=ct.CDLL('./libprop.so').series
series.argtypes=[ct.c_int]*3+[P,P,P,I,P,P,ct.c_double,P]
series.restype=None
def axis(law):
 nodes={'L7':range(-3,4),'L3':range(-1,2),'L2':range(2),'L1':[0],'unit':[0]}[law]
 w={abs(1-5*j):prod((F(1,5)-k)/(j-k) for k in nodes if j!=k) for j in nodes}
 if law!='unit':w[5]=F(1,25)
 return np.array(list(w),np.int32),np.array(list(w.values()),float)
U=np.roll(np.eye(5),-1,axis=0)
def cell(r):
 return np.linalg.eigh(np.diag(4-2*np.cos(2*np.pi*r*np.arange(5)/5))-U-U.T)
def predicted(law,r,j,dr):
 m,V=cell(r)
 d=np.delete(m-m[j],j)
 base=25/np.prod(d)
 stiff=V[:,j]@U@V[:,j]
 if dr=='W':return {'L7':1.,'L3':1.,'L2':5.,'L1':2.,'unit':1.}[law]
 return {'L7':1.,'L3':1.,'L2':1+4*stiff,'L1':1+base,'unit':base}[law]
def check(law,r,j,dr):
 s,b=axis(law)
 def eig(p):
  if dr=='W':return cell(r)[0][j]+np.sum(4*b*np.sin(s*p/2)**2)
  d=np.diag(2-2*np.cos(2*np.pi*r*np.arange(5)/5)).astype(complex)
  for k,w in zip(s,b):
   q=np.linalg.matrix_power(U,k)*np.exp(1j*p*k)
   d+=w*(2*np.eye(5)-q-q.conj().T)
  return np.linalg.eigvalsh(d)[j]
 def h(p):return (eig(p)-eig(0))/p**2
 c=(4*h(.001)-h(.002))/3
 return c,h(.1),h(.3)
def run(law,r,j,dr,sigma=160,g=5e-6,k=1024,pad=720):
 n=2*(7*sigma+pad)+1
 x=np.arange(n,dtype=float)-n//2
 c=np.exp(np.tanh(g*x));u0=np.exp(-.25*(x/sigma)**2)
 m,v=cell(r)
 if dr=='X':
  u0*=v[np.int32(x%5),j]
  V=2-2*np.cos(2*np.pi*r*(x%5)/5)
 else:V=np.full(n,m[j])
 u0/=np.linalg.norm(u0)
 steps,weights=axis(law)
 diag=V+2*np.sum(weights)
 top=(np.max(diag)+2*np.sum(abs(weights)))*max(c)**2+.01
 z=np.sqrt(.5*(1+np.cos(np.pi*(np.arange(k)+.5)/k))*top)
 times=np.array([80.,160.,320.])
 theta=times[:,None]*z
 coeff=dct(np.concatenate((np.cos(theta),np.sin(theta)/z)),type=2)/k
 coeff[:,0]*=.5
 out=np.zeros((6,n))
 series(n,k,len(steps),u0,c,diag,steps,weights,coeff,top,out)
 v=out[:3];u=out[3:]*c
 site=v*v+V*u*u
 Lu=diag*u
 moment=site@x
 en=np.sum(site,axis=1)
 # Include half-crossing bonds to a zero extension on both ends.
 for s,w in zip(steps,weights):
  Lu[:,s:]-=w*u[:,:-s]
  Lu[:,:-s]-=w*u[:,s:]
  edge=w*np.diff(np.stack([np.pad(u,((0,0),(s,0))),np.pad(u,((0,0),(0,s)))]),axis=0)[0]**2
  moment+=edge@(np.arange(n+s)-n//2-s/2)
  en+=edge.sum(axis=1)
 mid=moment/en
 alt=v*v+u*Lu
 ma=(alt@x)/alt.sum(axis=1)
 norm=g if g else 5e-6
 val=-2*(mid-u0**2@x)/(norm*times**2)
 return val,np.max(abs(en-1)),np.max(abs(mid-ma)),np.max(abs(out[:,np.r_[0:20,n-20:n]]))
if __name__=='__main__':
 with open('curvature.txt','w') as f,open('field.txt','w') as ff:
  for law in ['L7','L3','L2','L1','unit']:
   fd=err=en=alt=edge=0.
   for r,j,d in product([1,2],range(5),['X','W']):
    A=predicted(law,r,j,d)
    B=check(law,r,j,d)
    print(law,r,j,d,A,*B,file=f)
    fd=max(fd,abs(A-B[0]))
    plans=[(160,5e-6,1024,720)]
    if law=='L7':
     plans.extend([(w,5e-6,1024,720) for w in (4,10,40,80)])
     plans.extend([(160,g,1024,720) for g in (-5e-6,0.,1e-5)])
     plans.extend([(160,5e-6,1536,720),(160,5e-6,1024,1440)])
    for idx,p in enumerate(plans):
     obs,z,a,b=run(law,r,j,d,*p)
     print(law,r,j,d,*p,A,*obs,z,a,b,file=ff)
     en=max(en,z);alt=max(alt,a);edge=max(edge,b)
     if not idx:err=max(err,abs(A-obs[-1]))
   print('law maxCurvatureError maxFieldError maxEnergyDrift maxCenterDifference maxBoundary',law,fd,err,en,alt,edge,flush=True)
   f.flush();ff.flush()
