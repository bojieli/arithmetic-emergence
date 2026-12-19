"""Counter-resolved scalar acceleration and reduced acceleration on a small periodic ring."""
import math,random,cmath
from itertools import product
K=.20890894205034952
C=12*(1+K)
g=.032
d=4
k=K/d**2
j=1+K-k
D=math.tau/6
rng=random.Random(8273)
sites=list(product(range(6),range(6),range(18)))
def z(a):return cmath.exp(1j*D*(a%6))
def edges(i):
 x,y,w=i
 yield ((x+1)%6,y,w),0,k,k
 yield (x,(y+1)%6,w),x,k,k
 yield (x,y,(w+1)%18),0,k,k*5/6
 yield (x,y,(w+5)%18),0,0,k/6
 yield (x,y,(w+6)%18),0,j,0
def T(a):
 y=a.copy()
 for i in sites:
  for l,r,weight,_ in edges(i):
   t=weight*(a[i]-a[l])/C
   y[i]-=t
   y[l]+=t
 return y
def psi(x,y):return z(-2*x*y)*(1 if y%3==0 else (math.sqrt(3)-1)/2)
def L(x,y):
 return 4*psi(x,y)-psi(x-1,y)-psi(x+1,y)-z(2*x)*psi(x,y+1)-z(-2*x)*psi(x,y-1)
err=max(abs(L(x,y)-(3-math.sqrt(3))*psi(x,y)) for x,y,w in sites)
print('clock eigenvector residual',err);assert err<1e-13
def f():return rng.uniform(-.8,.8)
n={i:f()for i in sites}
F={i:complex(f(),f())for i in sites}
R={i:complex(f(),f())for i in sites}
u={i:[n[i]+(F[i]*z(t)+R[i]*z(2*t)).real for t in range(6)]for i in sites}
def activation(S):return {i:a/math.hypot(1,a)for i,a in S.items()},{i:(1+a*a)**-1.5 for i,a in S.items()}
def scalar():
 mean={i:sum(u[i])/6 for i in sites}
 S=T(mean);B,P=activation(S)
 v={i:[a-mean[i]+S[i]for a in u[i]]for i in sites}
 force={i:[0.]*6 for i in sites}
 flux={i:[0.]*6 for i in sites}
 terms={i:-S[i]**5/d**4 for i in sites}
 for i in sites:
  for l,r,w,t in edges(i):
   for a in range(6):
    b=(a+r)%6
    delta=v[i][a]-v[l][b]
    bare=w*(u[i][a]-u[l][b])
    signal=g*t*(B[i]+B[l])*delta
    force[i][a]-=bare;force[l][b]+=bare
    flux[i][a]+=signal;flux[l][b]-=signal
    terms[i]+=g*t*P[i]*delta**2/12
    terms[l]+=g*t*P[l]*delta**2/12
 meanFlux={i:sum(flux[i])/6 for i in sites}
 src=T({i:terms[i]+meanFlux[i]for i in sites})
 return {i:[force[i][a]+flux[i][a]-meanFlux[i]+src[i] for a in range(6)]for i in sites}
def modal():
 S=T(n);B,P=activation(S)
 N={i:0. for i in sites};A={i:0j for i in sites};Q=A.copy()
 terms={i:-S[i]**5/d**4 for i in sites}
 for i in sites:
  for l,r,w,t in edges(i):
   ds=S[i]-S[l];dn=n[i]-n[l];df=F[i]-z(r)*F[l];dr=R[i]-z(2*r)*R[l]
   strength=g*t*(B[i]+B[l])
   energy=.5*g*t*(ds*ds+.5*(abs(df)**2+abs(dr)**2))
   terms[i]+=strength*ds+P[i]*energy
   terms[l]+=-strength*ds+P[l]*energy
   N[i]-=w*dn;N[l]+=w*dn
   for mode,delta,harm in [(A,df,1),(Q,dr,2)]:
    h=(strength-w)*delta
    mode[i]+=h;mode[l]-=z(-r*harm)*h
 src=T(terms)
 return {i:[N[i]+src[i]+(A[i]*z(a)+Q[i]*z(2*a)).real for a in range(6)]for i in sites}
a=scalar();b=modal()
diff=max(abs(x-y)for i in sites for x,y in zip(a[i],b[i]))
leak=max(abs(sum(((-1)**t)*a[i][t] for t in range(6))/6)for i in sites)
print('scalar versus modal maximum force difference',diff,'third mode leak',leak)
assert max(diff,leak)<1e-13
