import json,math
from pathlib import Path
def profile(omega):
 d=.0025
 l=1-omega**2
 def force(x):return x*(l+x*x*(-2+.9*x*x))
 top=math.sqrt((1+math.sqrt(1-.9*l))/.9)
 def shoot(x):
    vals=[x];r=d;v=force(x)*d/3;x+=v*d/2
    while r<36:
        vals.append(x)
        a=force(x)-2*v/r
        k=v+d*a/2;b=force(x+d*v/2)-2*k/(r+d/2)
        j=v+d*b/2;c=force(x+d*k/2)-2*j/(r+d/2)
        t=v+d*c;f=force(x+d*j)-2*t/(r+d)
        x+=d*(v+2*k+2*j+t)/6;v+=d*(a+2*b+2*c+f)/6;r+=d
        if x<0:return True,vals
        if v>0:return False,vals
    return x<1e-9,vals
 a=math.sqrt((1-math.sqrt(1-.9*l))/.9);b=top
 best=[]
 for _ in range(65):
    m=(a+b)/2
    over,y=shoot(m)
    if over:b=m
    else:a=m
    if len(y)>len(best):best=y
 assert best[0]>.8
 # join when tail has the asymptotic logarithmic derivative
 m=min(range(12*400,len(best)-1),key=lambda n:abs((best[n+1]-best[n-1])/(2*d*best[n])+math.sqrt(l)+1/(n*d)))
 y=best[:m+1]
 for i in range(m+1,15001):y.append(y[m]*m/i*math.exp(-math.sqrt(l)*d*(i-m)))
 Q=E=R=0
 for i in range(1,len(y)-1):
    x=y[i];r=i*d;v=(y[i+1]-y[i-1])/(2*d)
    q=4*math.pi*r*r*d;Q+=q*omega*x*x;E+=.5*q*((1+omega**2)*x*x+v*v-x**4+.3*x**6);R+=q*omega*x*x*r*r
 print(omega,top,best[0],d*len(best),d*m,y[m],E,Q,E/Q,math.sqrt(R/Q))
 Path('auditshape'+str(round(100*omega))+'.dat').write_text('\n'.join(map(str,y)))
for o in [.60,.55,.65]:profile(o)
