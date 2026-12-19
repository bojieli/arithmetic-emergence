"""System LAPACK Hermitian eigensolve, no external Python modules."""
import ctypes as ct
from ctypes.util import find_library
from array import array
from math import pi,cos
import cmath
D=ct.c_double
I=ct.c_int
lib=ct.CDLL(find_library('lapack') or find_library('openblas') or find_library('Accelerate'))
def solve(a,n,vectors=False):
 buf=(D*len(a)).from_buffer(a)
 lwork=I(64*n)
 work=(D*(2*lwork.value))()
 rw=(D*(3*n))()
 vals=(D*n)()
 N=I(n)
 info=I()
 lib.zheev_.restype=None
 lib.zheev_(b'V' if vectors else b'N',b'U',ct.byref(N),buf,ct.byref(N),vals,work,ct.byref(lwork),rw,ct.byref(info),I(1),I(1))
 assert info.value==0
 return list(vals),[[complex(a[2*(n*j+i)],a[2*(n*j+i)+1]) for i in range(n)] for j in range(n)] if vectors else None
def put(a,n,i,j,z):
 a[2*(n*j+i)]+=z.real
 a[2*(n*j+i)+1]+=z.imag
def harper(r,kx,ky):
 h=array('d',[0])*50
 for i in range(5):
  put(h,5,i,i,2*cos(2*pi*r*i/5+ky))
  for s in [-1,1]:
   put(h,5,i,(i+s)%5,cmath.exp(1j*s*kx))
 return solve(h,5,True)
def full(q,k,K,W):
 n=625
 a=array('d',[0])*(n*n*2)
 def idx(x,y,w,z):return ((x%5*5+y%5)*5+w%5)*5+z%5
 for i in range(n):
  x,y,w,z=i//125,i//25%5,i//5%5,i%5
  for h,t in [(1,K),(5,W)]:
   for j in [h,-h]:
    for l,m in enumerate((idx(x+j,y,w,z),idx(x,y+j,w,z+q*j*x),idx(x,y,w+j,z))):
     put(a,n,i,i,t)
     put(a,n,i,m,-t*cmath.exp(1j*j*k[l]))
 return solve(a,n)[0]
