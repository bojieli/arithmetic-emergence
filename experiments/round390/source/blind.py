import numpy as np,math
from fractions import Fraction
rng=np.random.default_rng(390)
def observe(y):
 f=abs(np.fft.rfft(y-y.mean()))
 if np.ptp(y)<1e-10:return None
 return Fraction(1+int(np.argmax(f[1:])),len(y))
def generate(n,r,commuting):
 x,z=np.indices((n,n))
 q=np.cos(2*np.pi*r*z/n+rng.uniform(0,6.28))
 F=q+q*q/2
 out=6*F
 for j,w in zip([1,4,6,9,11,14,16],[73920,13860,-9240,-2464,2016,264,-231]):
    s=j if commuting else j*x
    out-=w/78125*(np.roll(F,j,0)+np.roll(F,-j,0)+2*F+F[x,(z+s)%n]+F[x,(z-s)%n])
 y=-((1+q)*out/8).mean(1)
 return np.roll(np.tile(y,rng.integers(3,9)),rng.integers(n))*rng.uniform(.2,5)+rng.normal()
cases=[]
for n in range(5,65):
 for r in range(1,n):
    truth=Fraction(min(r,n-r),n)
    if truth.denominator<4:continue
    y=generate(n,r,False)
    noise=rng.normal(size=len(y))*np.std(y)
    cases.append([observe(v)==truth for v in (y,y+.25*noise,y+noise,y[:-1])]+[observe(generate(n,r,True)) is None])
print(len(cases),np.sum(cases,axis=0))
assert all(c[0] and c[-1] for c in cases)
