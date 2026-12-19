from fractions import Fraction as F
from itertools import product
from math import comb,lcm
import numpy as np
B=F(19,20)
def T(a):return F(a,10**10)/(4*B)
tlo,thi=T(9045084971),T(9045084972)
# μ lower via the abelian mode, upper via Sylvester's criterion on the graph.
def gap():
 import sys
 from pathlib import Path
 sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round718/mixing'))
 from cell import M
 assert 4*B*tlo*8-5>0 and (4*B*tlo*8-5)**2<5
 a=4*B*thi
 L=[[int(a.numerator*8*(i==j)-int(8*M[i,j])*a.denominator) for j in range(125)] for i in range(125)]
 prev=1
 for k in range(125):
    pivot=L[k][k]
    assert pivot>0
    for i in range(k+1,125):
        for j in range(i,125):
            val,rem=divmod(L[i][j]*pivot-L[i][k]*L[k][j],prev)
            assert not rem
            L[i][j]=L[j][i]=val
    prev=pivot

def terms(q,h,T):
 r=1+h
 D=q*q*(1+r*T)**2+(1-q)**2/2
 N=4*B*q*T*h*(3+(T-2+2*q*T)*r+q*T*T*r*r-q*T*r**3)
 return N,D

# Exact power-to-Bernstein transformation by interpolation on a tensor grid.
def inverse(n):
 a=[[F(comb(n,j)*i**j*(n-i)**(n-j),n**n) for j in range(n+1)]+[F(j==i) for j in range(n+1)] for i in range(n+1)]
 for i in range(n+1):
    a[i]=[v/a[i][i] for v in a[i]]
    for j in range(n+1):
        if i!=j:a[j]=[u-a[j][i]*v for u,v in zip(a[j],a[i])]
 return np.array([row[n+1:] for row in a],dtype=object)
def bern(hi,mode):
 ns=(2,4,3)
 arr=np.empty(tuple(n+1 for n in ns),dtype=object)
 for idx in np.ndindex(arr.shape):
    q,h,t=[F(i,n) for i,n in zip(idx,ns)]
    if mode in ('axis','peraxis'):q=F(1)
    if mode=='equal':q=F(1);t/=3
    N,D=terms(q,h,t*thi)
    arr[idx]=hi*hi*D-(3 if mode in ('equal','peraxis') else 1)*N
 for axis,n in enumerate(ns):
    a=np.moveaxis(arr,axis,0)
    a[:]=(inverse(n)@a.reshape(n+1,-1)).reshape(a.shape)
 den=lcm(*(x.denominator for x in arr.flat))
 return np.array([int(x*den) for x in arr.flat],dtype=object).reshape(arr.shape)
def split(arr,ax):
 v=np.moveaxis(arr,ax,0)
 n=len(v)-1
 left=np.empty_like(v);right=left.copy()
 for j in range(n+1):
    left[j]=v[0]*2**(n-j);right[n-j]=v[-1]*2**(n-j)
    v=v[:-1]+v[1:]
 return np.moveaxis(left,0,ax),np.moveaxis(right,0,ax)
def certify(hi,mode):
 stack=[(bern(hi,mode),0)]
 boxes=depth=0
 while stack:
    a,n=stack.pop()
    boxes+=1;depth=max(n,depth)
    if min(a.flat)>0:continue
    assert max(a.flat)>0 and n<110
    # split only non-monotone dimensions; collapse monotone ones at their worst end
    for i in range(3):
        if a.shape[i]==1:continue
        d=np.diff(a,axis=i)
        if min(d.flat)>=0:a=np.take(a,[0],axis=i)
        elif max(d.flat)<=0:a=np.take(a,[-1],axis=i)
    if min(a.flat)>0:continue
    ax=max((i for i in range(3) if a.shape[i]>1),key=lambda i:max(abs(np.diff(a,axis=i)).flat))
    for v in split(a,ax):stack.append((v,n+1))
 print(mode,'upper',float(hi),'boxes',boxes,'depth',depth)
if __name__=='__main__':
 gap()
 print('graph bracket',float(4*B*tlo),float(4*B*thi))
 q=F('0.503706');h=F('0.32716632')
 num,den=terms(q,h,tlo)
 assert num>F('.44575389')**2*terms(q,h,thi)[1]
 assert h<F(1,2) # numerator increases in T since 3−2ρ>0
 assert F('.446')**2*(1+h)<4*B*h
 print('lower via witness',float(num/den)**.5)
 certify(F('.44575390'),'all')
 certify(F('.378283'),'axis')
 certify(F('.350631'),'equal')
 certify(F('.65520455'),'peraxis')
 for mode,d,splits,lower in [('axis',1,1,'.37828251'),('equal',3,3,'.35063089'),('peraxis',1,3,'.65520454')]:
    h=F('.27251164' if d==3 else '.31870795')
    num=terms(F(1),h,tlo/d)[0];den=terms(F(1),h,thi/d)[1]
    assert h<F(1,2) and num*splits>F(lower)**2*den
    assert F(lower)**2*(1+h)<4*B*h*splits
    print(mode,'lower',lower)
 # equal .5 each axis, r=.5 at fixed rho. U=(1/3,1/3,1/3)
 h=F('.31870795');rho=1+h
 maxD2=F(1,4)*rho/(B*h*(1+tlo*rho))
 lower=B*(1+tlo*rho)**3/(1+thi*rho*rho)**2*(1-maxD2/12)
 print('per-axis .5 each, r=.5 speed >1.00168',float(lower)**.5)
 assert lower>F('1.00168')**2
