"""Fixed-point integer interval arithmetic, independent of numerical roots except candidate brackets."""
from check import *
S=10**96
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def mul(x,y):
 a=x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]
 return min(a)//S,-(-max(a)//S)
def div(x,b):return x[0]//b,-(-x[1]//b)
def I(n):return n*S,n*S
def atan_inv(n):
 t=I(0)
 for j in range(110):t=add(t,div(I((-1)**j),n**(2*j+1)*(2*j+1)))
 return add(t,(-1,1))
PI=add(mul(I(16),atan_inv(5)),mul(I(-4),atan_inv(239)))
def trig(t,sign=-1):
 # |t|<=4. Truncated cos/cosh with absolute remainder < exp(4)*4^182/182! < 10^-96.
 assert max(map(abs,t))<=4*S
 z=mul(I(sign),mul(t,t));a=b=I(1)
 for n in range(1,91):
  a=div(mul(a,z),2*n*(2*n-1));b=add(b,a)
 return add(b,(-1,1))
def Pmake(q,r):
 D=[mul(I(2),trig(div(mul(I(2*min(j*r%q,q-j*r%q)),PI),q))) for j in range(q)]
 def P(t):
  def det(diag):
   prev,x=I(0),I(1)
   for d in diag:
    prev,x=x,add(mul(add(t,neg(d)),x),neg(prev))
   return x
  # cycle determinant with x=0,y=0 plus 4
  return add(add(det(D),neg(det(D[1:-1]))),I(2))
 return P
def bracket(P,t,target,rad):
 x=round(t*10**15)*(S//10**15)
 a,b=x-rad,x+rad
 f,g=P((a,a)),P((b,b))
 assert f[1]<target<g[0] or g[1]<target<f[0],(t,target,f,g)
 return a,b
def lower(x):return min(abs(x[0]),abs(x[1])) if x[0]*x[1]>0 else 0
def bound(A,B):
 # All q disjoint connected inverse intervals |P|<=R by two sign-bracketed roots per level
 bands=[(min(x[0],y[0]),max(x[1],y[1]))for x,y in zip(A,B)]
 assert all(max(x[0],y[0])>min(x[1],y[1])for x,y in zip(A,B))
 gaps=[y[0]-x[1]for x,y in zip(bands,bands[1:])]
 assert min(gaps)>0
 prod=[]
 for i,(a,b) in enumerate(bands):
  z=S
  for j,(c,d) in enumerate(bands):
   if i!=j:z=(z*max(c-b,a-d))//S
  prod.append(z)
 return bands,min(gaps),min(prod)
def check5(r,P,bands):
 # Explicit R=5,4.25 bands and radius boundary, all brackets rational
 R=[0,5*S,17*S//4][r]
 c=15-10*cos(tau*r/5)
 crit=[sqrt((30+h*sqrt(900-20*c))/10)for h in (-1,1)]
 cuts=[-4,-crit[1],-crit[0],crit[0],crit[1],4]
 def solve(target):
  roots=[]
  for a,b in zip(cuts,cuts[1:]):
   for _ in range(60):
    m=(a+b)*.5
    if (poly(r,m)-target/S)*(poly(r,a)-target/S)<=0:b=m
    else:a=m
   roots.append(bracket(P,(a+b)*.5,target,S//10**13))
  return roots
 z,gap,pr=bound(solve(R),solve(-R))
 alpha=[0,135,70][r]
 assert 4*trig(div(I(5*alpha),1000),1)[1]<R
 # q5 closed form with interval coefficient. Critical values.
 cI=add(I(15),mul(I(-10),trig(div(mul(I(2*r),PI),5))))
 def deriv(t):
  tt=mul(t,t)
  return add(cI,mul(tt,add(mul(I(5),tt),I(-30))))
 mreal=min(lower(deriv((a,a))) for pair in bands for a in pair)
 mcomplex=min(lower(deriv((a,a))) for pair in z for a in pair)
 assert mreal>0 and mcomplex>0
 print('refined',r,'min_real_der',mreal*10**8//S/1e8,'min_strip_der',mcomplex*10**8//S/1e8,'Pj_norm_bound',(9**4*S+mcomplex-1)//mcomplex)
 cells=[bracket(deriv,t,0,S//10**14) for t in crit]
 for group in [bands,z]:
  for (a,b),t,(c,d) in zip(group,[neg(u)for u in reversed(cells)]+cells,group[1:]):
   assert b<t[0]<t[1]<c
 assert 5*(4*trig(div(I(2*alpha),1000),1)[1]*S+16*trig(div(I(alpha),1000),1)[1]**2)<103*S**2
 assert 103**2*S<250*16*mcomplex
 critI=[P(t)for t in cells]
 lo=min(map(lower,critI));hi=min(max(map(abs,z))for z in critI)
 a=[0,145838653,75772522][r]
 assert 4*trig(div(I(5*a),10**9),1)[1]<lo<=hi<4*trig(div(I(5*(a+1)),10**9),1)[0]
 print('strip',r,'radius_nanounits',a,a+1,'cert_milli',alpha,'Re_gap_lower',gap*10**8//S/10**8,'der_lower',pr*10**8//S/10**8,'Pj_norm_bound',(9**4*S+pr-1)//pr)
def run():
 print('q r min_gap_lower min_der_lower critical_abs_minus4_lower')
 for q in [5,25]:
  for r in range(1,q//2+1):
   if gcd(r,q)!=1:continue
   P=Pmake(q,r)
   plus,minus=[[bracket(P,t,j*4*S,S//10**13) for t in eig(q,r,x,x)]for x,j in [(0,1),(pi/q,-1)]]
   B,g,p=bound(plus,minus)
   mids=[(x[1]+y[0])//2 for x,y in zip(B,B[1:])]
   h=min(lower(P((m,m))) for m in mids)-4*S
   assert h>0 and p>0
   if q==25:assert 4*trig(div(I(25*35),10**8),1)[1] < 4*S+h
   print(q,r,g*10**14//S/1e14,'%.9g'%(p/S),'%.9g'%(h/S))
   if q==5:check5(r,P,B)
if __name__=='__main__':run()
