from math import fsum
def score(v,r):
 m=fsum(v)/5
 L=[u for u in v if u<m]
 H=[u for u in v if u>=m]
 if len(L)==2:L,H=H,L
 if len(L)!=3:return -1.
 a=fsum(L)/3;b=fsum(H)/2
 den=(b-a)*r*r
 if den==0:return -1.
 l=[(x-a)/den for x in L];h=[(x-b)/den for x in H]
 u=fsum(x*x for x in l);w=fsum(x*x for x in h)
 X=5*(u+w)/6;Y=7.5*w-5*u+25/6*r*r*fsum(x**3 for x in l+h)
 return (3*X-2*Y+r**4*(3*X*X-Y*Y)+r**8*X**3)/(12.5*(1+X*r**4)**3)
