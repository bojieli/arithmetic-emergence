"""Supplemental first-order mixing at the neutral crossing, independent of bias sweeps."""
from diagnostic import D,C,fit,derivatives
a,b,*_=fit(D(0))
d,e=[derivatives(u,D(0))[0] for u in (a,b)]
m=2*(50+e)/(100+d+e)
n=2-m
def mm(A,B):
 return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def det(A):return A[0][0]*A[1][1]-A[1][0]*A[0][1]
def tr(A):return A[0][0]+A[1][1]
def minus(A):return [[-x for x in r] for r in A]
def pair(l):
 X=Y=[[1,0],[0,1]]
 B=Q=[[0,0],[0,0]]
 for U,F,V in [(a,d,m),(b,e,n),(-b,e,n),(-a,d,m)]:
  L=[[2+(F-l)/25,-1],[1,0]]
  H=[[2+(F-C+l)/25,-1],[1,0]]
  Z=[[V/(125*U),0],[0,0]]
  X,B,Q,Y=mm(L,X),add(mm(L,B),mm(Z,Y)),add(mm(H,Q),mm(Z,X)),mm(H,Y)
 return X,B,minus(Q),minus(Y)
def gap(l):
 X,_,_,Y=pair(l)
 return tr(X)-tr(Y)
def inspect():
 lo,hi=D(0),D('.001')
 for k in range(100):
  l=(lo+hi)/2
  if gap(l)>0:lo=l
  else:hi=l
 X,B,Q,Y=pair(l)
 coeff=4*(det(B)+det(Q)+tr(mm(B,Q)))
 h=D('1e-15');slope=(gap(l+h)-gap(l-h))/(2*h)
 width=(-coeff).sqrt()/abs(slope)
 rate=(-coeff).sqrt()/(4*D('.8')*(1-(tr(X)/2)**2).sqrt())
 return {k:float(v) for k,v in dict(crossing=l,discriminant2=coeff,trace_slope=slope,halfwidth=width,rate=rate).items()}
if __name__=='__main__':print(inspect())
