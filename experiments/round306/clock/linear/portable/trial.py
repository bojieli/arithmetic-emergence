from math import pi,cos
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
