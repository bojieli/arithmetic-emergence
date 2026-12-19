import sys,math
from pathlib import Path
sys.path.insert(0,str(Path('..').resolve()))
from design import *
from eig import solve,put
from array import array
def leg(n,a,b):
    out=[]
    for j in range(n):
        x=cos(pi*(j+.75)/(n+.5))
        for _ in range(20):
            s,t=1.,x
            for l in range(2,n+1):s,t=t,((2*l-1)*x*t-(l-1)*s)/l
            deriv=n*(s-x*t)/(1-x*x)
            z=x-t/deriv
            if abs(z-x)<2e-16:break
            x=z
        out.append(((a+b+(b-a)*x)*.5,(b-a)/((1-x*x)*deriv*deriv)))
    return out
def bes(l,x):
    if x>l+.5:
        s=sin(x)/x
        if not l:return s
        t=(s-cos(x))/x
        for i in range(1,l):s,t=t,(2*i+1)*t/x-s
        return t
    a=1.
    for k in range(1,l+1):a*=x/(2*k+1)
    b=a
    for k in range(1,100):
        a*=-.5*x*x/(k*(2*l+2*k+1));b+=a
        if abs(a)<1.e-16*abs(b):break
    return b
def run(P,n=56,z=32):
    data=leg(n,0,P);q=leg(z,0,4)
    w=[hypot(mass,speed*x) for x,b in data]
    td=[4.95,4.05]
    out=[]
    for l in range(18):
        B=[[sqrt(2*d*b/pi)*r*x*bes(l,r*x) for r,d in q]for x,b in data]
        A=array('d',[0.])*(2*n*n)
        for i,y in enumerate(B):
            for j in range(i+1):
                v=sum(x*t for x,t in zip(y,B[j]))*sum(cos(a*(w[i]-w[j]))for a in td)/len(td)
                put(A,n,j,i,v)
        roots=solve(A,n)[0]
        out.append(roots[-1])
    print(P,*[round(v,8)for v in out[:8]],max(out),flush=True)
if __name__=='__main__':
    for p in (2*pi/5,1.884955592,2.18,3.27,6.28):run(p)
