from pathlib import Path
import sys
sys.path.insert(0,'../../round250/stress')
from core import *
from math import prod
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mul(x,s):return [a*s for a in x]
def unit(x):return mul(x,1/hypot(*x))
def matrix(f):return [[f(i,j)for j in range(3)]for i in range(3)]
def deform(u,g):return matrix(lambda i,j:int(i==j)+(g-1)*u[i]*u[j])
def mm(a,b):return matrix(lambda i,j:sum(a[i][k]*b[k][j] for k in range(3)))
def spectrum(M):
 a=array('d',[0])*18
 for i in range(3):
  for j in range(3):put(a,3,i,j,M[i][j])
 d,v=solve(a,3,True)
 return d,[[x.real for x in row]for row in v]
def coeff(r,e,p):
 h=.2*e;H=4*h
 x,y,z=Q=mul(p,h)
 k=K*e**2;J=1+K-k
 a=cell(r,x,y)[0];gaps=[a[0]-s for s in a[1:]]
 B=10/prod(gaps);C=2*sum(1/s for s in gaps)
 ds=[B*sin(5*x),B*sin(5*y),0.]
 l,t,_=features(r,0,e,Q)
 m=2+eta+1/eta;u=.04*l;F=m-2-u;G=2*m-(m+2)*u+u*u;gp=2*u-m-2
 f=.02*F*G;fp=.02*.04*(F*gp-G);fpp=.02*.04**2*(2*F-2*gp)
 c=sqrt(shape(0)[2]**2/16*(k+25*J))
 slope=(f+l*fp)/sin(t)
 bend=(2*fp+l*fpp-cos(t)*slope**2)/sin(t)
 grad=[10*J*sin(5*q)+k*(2*sin(q)if i==2 else ds[i])for i,q in enumerate(Q)]
 def curve(i,j):
  a=50*J*cos(5*Q[i])+(2*k*cos(z)if i==2 else 5*k*B*cos(5*Q[i]))
  return h*h/H*(slope*((a if i==j else 0)-k*C*ds[i]*ds[j])+bend*grad[i]*grad[j])
 v=mul(grad,h*slope/H)
 return t/H,v,matrix(curve),c
def check(r,e,p):
 E,v,M,c=coeff(r,e,p)
 def f(q):return features(r,0,e,mul(q,.2*e))[1]/(.8*e)
 errs=[]
 for a in [[1,0,0],[0,1,0],[0,0,1],[1,2,3]]:
  b=unit(a)
  def diff(d):
   plus,minus=[f([x+s*d*y for x,y in zip(p,b)])for s in (1,-1)]
   return (plus-minus)/(2*d),(plus+minus-2*E)/d**2
  x,y=diff(.002);z,w=diff(.004)
  errs.append(max(abs((4*x-z)/3-dot(v,b)),abs((4*y-w)/3-dot([dot(row,b)for row in M],b))))
 return max(errs)
