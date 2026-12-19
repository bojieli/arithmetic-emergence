"""Explicitly opt in with install() in a fresh process after importing stencil."""
import stencil
from lattice import *
import lattice
original=lattice.onshell
@cache
def improvement(n,r,p,q):
 a=ang(n,p);b=ang(n,q);k=plus(p,q,-1)
 _,J=core.delta(r,0,1/n,a[1:],mul(b[1:],-1))
 assert len(a[1:])==len(b[1:])==3
 d=skew(n,k);G=metric(n,k[1:]);H=.8/n
 w=prod(((1+2*cos(t)+2*cos(2*t))/5)**2 for t in ang(n,k)[1:])*form(n,r,p,q)
 A=[[sum((v[i]*v[j].conjugate()).real for v in J[1:])/(G[i+1]*G[j+1]*H*H)-int(i==j)for j in range(3)]for i in range(3)]
 _,x,y,z=d;X=((0,-z,y),(z,0,-x),(-y,x,0))
 return mtx(lambda i,j:-w*.25*sum(X[i-1][a]*A[a][b]*X[j-1][b]for a in range(3)for b in range(3)) if i*j else 0.)
@cache
def improved(n,r,p,q):return add(original(n,r,p,q),improvement(n,r,p,q))
def install():lattice.onshell=improved
