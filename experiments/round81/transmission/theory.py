"""Unforced Floquet phase, adiabatic steady value and window prediction."""
from math import sin,cos,pi,log,acos,sqrt
h=.19671567867310397
A=84.7944954564049
D=1/h**2
B=A*(1-(16-.2*log(A))/D)
def dispersion(N,k):
    return 4*sin(5*pi*k/N)**2+sin(pi*k/N)**2

def tangent(N,k):
    return [2-h*h*(dispersion(N,k)+.8-.2*log(abs(u))) for u in [A,B,-B,-A]]

def phase(N,k):
    a,b,c,d=1.,0.,0.,1.
    for t in tangent(N,k): a,b,c,d=t*a-c,t*b-d,a,b
    return acos((a+d)/2)/4

def static(N,k):
    a,b,_,_=tangent(N,k)
    x,y=1-a,1-b
    return h*h*(y-1)/(x*y-1)

def schedule(N):
    T=2*pi/phase(N,1)
    return [8*round(z*T/8) for z in (1.5,2.,3.)]

def transmission(x,mode):
    if mode==0:
        return abs(pi*pi*cos(x/2)/(pi*pi-x*x))
    return abs(8*pi*pi*sin(x/2)/(x*(4*pi*pi-x*x)))

def predict(N,k,R,mode):
    # Purely linear forced response on the given lattice.
    t=tangent(N,k);u=v=0.;s=static(N,k)
    out=[]
    for n in range(R+4096+1):
        if n>=R and n%8==0:out.append(u/s-1)
        x=min(1.,n/R)
        src=.5-.5*cos(pi*x) if mode==0 else x-sin(2*pi*x)/(2*pi)
        u,v=t[n%4]*u-v+h*h*src,u
    return out

if __name__=='__main__':
    for N in (400,600,800,1000):
        for R in schedule(N):
            print(N,R,*['%.8g'%transmission(R*phase(N,1),mode) for mode in (0,1)])
