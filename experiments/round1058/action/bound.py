from test import *
from scipy.optimize import brentq
# positive-series lower and upper integral by exact moments
from fractions import Fraction
from math import factorial
def fmul(p,q):
    z=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):z[i+j]+=a*b
    return z
def moment(k):
    z=0
    for p in [[0,0,0,10,-15,6],[1,0,0,-20,30,-12],[-1,0,0,10,-15,6]]:
        m=[1]
        for _ in range(k):m=fmul(m,p)
        z+=sum(Fraction(x,i+1) for i,x in enumerate(m))*120
    return z+180
A=[moment(k)for k in (2,4,6)]
def upper(e):
    return sum(e**k*float(a)/factorial(k) for k,a in zip((2,4,6),A))+540*e**8/factorial(8)*1.001
def details(q,j,e):
    _,a=raw(q,960,e,j)
    t=np.arange(880,961)
    f=upper(e)
    y=a[t]*e*e
    z=(y-f)*1e6
    k=brentq(lambda b:upper(b*e)-y.mean(),.5,1.5)
    p=extract(q,720,e,j,None)[0]
    return np.r_[z.min(),z.mean(),z.max(),(z>0).sum(),k,p,(y.mean()-upper(p*e))*1e6]
if __name__=='__main__':
    print('moments',A)
    for e in [.008,.004]:
        print('strength upper micro',e,upper(e)*1e6)
        for q in 'lmp':
            for j in [1,0,2]:
                print(q,j,'min mean max excess,count, needed coupling,single p, adjusted μtime',details(q,j,e).round(6))
