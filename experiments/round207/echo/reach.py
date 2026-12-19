import math
K=.20890894205034952;e=.125;k=K*e*e;J=1+K-k;C=12*(1+K);lam=J/C
r=1+.04*(.2*math.log(84.79318771573914)-.8);g=[1,r,r,1]
E={0,1,-1,5,-5};F={0,1,-1,4,-4}
def reach(W,law):
 jumps=E if law=='free'else {u+v+w for u in E for v in E for w in (F if law=='full'else {0})}
 a={0}
 for n in range(1,W+1):
  a={(z+q)%(2*W)for z in a for q in jumps}
  if W in a:return n
 raise ValueError
def tangent(W):
 n=reach(W,'free')
 coeff=sum(math.comb(n,abs(b))*k**abs(W-5*b)*J**abs(b) for b in range(-n,n+1)if abs(b)+abs(W-5*b)==n)
 return n,.04**n*coeff/g[n%4]
def first(W,h,gamma):
 if W==10 and not gamma:return -.02*e**4*62*lam**6*h**5/r
 if W==14:return -.04*gamma*lam*.2*k*(lam*h)**2*(1/math.sqrt(1+(lam*h)**2)+.5/(1+(lam*h)**2)**1.5)/r
