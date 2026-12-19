from math import *
from fractions import Fraction as F
# Compact Wxx=-Wyy=G(t) F(r), leading to T00=(dxx-dyy)W, T0x=-dtxW, T0y=dtyW, Txx=-Tyy=dttW.
R=.25
def G(x,n):
 # time polynomial and derivatives, n=-1 specifies integral from zero
 if x<=0:return 0.
 if x>=1 and n>=0:return 0.
 if x>.5:return (allG-G(1-x,-1) if n==-1 else (-1)**n*G(1-x,n))
 return 4**8*fsum((-1)**j*comb(8,j)*factorial(8+j)/factorial(8+j-n)*x**(8+j-n) for j in range(9))
allG=4**8*factorial(8)**2/factorial(17)
def A(s,n,N=128):
 # d^n/ds^n of the radial retarded potential coefficient
 if s<=-R or s>=1+R:return 0.
 terms=[]
 for i in range(1,N):
  r=R*i/N
  val=r*(1-(r/R)**2)**5*(G(s+r,n-1)-G(s-r,n-1))
  terms.append((4 if i%2 else 2)*val)
 return fsum(terms)*R/(6*N)
def curvature(s,d,N=128):
 a=[A(s,n,N) for n in range(5)]
 return -a[4]/d-2*a[3]/d**2-3*a[2]/d**3-3*a[1]/d**4-3*a[0]/d**5
def via_metric(s,d,h):
 # At fixed t=d+s, on-axis radial derivative finite differences of the retarded field.
 def U(t,r):return A(s+t-r,0)/ (d+r)
 def U2(r):return (U(-h,r)-2*U(0,r)+U(h,r))/(h*h)
 Ut4=(U(-2*h,0)-4*U(-h,0)+6*U(0,0)-4*U(h,0)+U(2*h,0))/(h**4)
 Ut2r=(U2(h)-U2(-h))/(2*h)
 Ur=(U(0,h)-U(0,-h))/(2*h)
 Urr=(U(0,h)+U(0,-h)-2*U(0,0))/(h*h)
 return -Ut4+2*Ut2r/d-Urr/d**2+Ur/d**3
with open('causal.txt','w')as out:
 print('distance retarded_time difference_curvature d_times_signal far_limit quadrature_diff finite_diff_errors_h_0.01_0.005_0.0025',file=out)
 for d in (2,10,50,250):
  for s in (-.5,-.25,-.1,.25,.42,.5,.75,1.25,1.5):
   u=curvature(s,d)
   print(d,s,u,u*d,-A(s,4),abs(u-curvature(s,d,64)),*[abs(u-via_metric(s,d,h)) for h in (.01,.005,.0025)],file=out)
   assert not(s<=-R or s>=1+R) or u==0
with open('exchange.txt','w')as out:
 print('v K00 K0v Kvv static_Gram_det massless_fraction',file=out)
 for v in map(F,['.5','.68','.9','.99','.999','1']):
  # both point packet stresses conserved for a transverse spacelike exchange
  def K(a,b):return 2*(1-a*b)**2-(1-a*a)*(1-b*b)
  assert K(v,v)==(1-v*v)**2 and K(0,v)==1+v*v
  print(*map(float,[v,K(0,0),K(0,v),K(v,v),K(v,v)-K(0,v)**2,1-v*v]),file=out)
 # null k parallel to z: only two transverse stresses survive
 for j in range(1000):
  x,y,z,a,b,c=[F((q*j+7*j*j)%101-50,67) for q in (3,5,7,11,13,17)]
  T=[[a,b,c,a],[b,x,z,b],[c,z,y,c],[a,b,c,a]]
  assert all(T[0][i]==T[3][i] for i in range(4))
  eta=(-1,1,1,1)
  pole=sum(eta[i]*eta[l]*T[i][l]**2 for i in range(4)for l in range(4))-sum(eta[i]*T[i][i] for i in range(4))**2/2
  assert pole==((x-y)**2)/2+2*z*z and pole>=0
