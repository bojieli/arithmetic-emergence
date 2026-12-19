from math import sqrt,pi,exp,erf,log
from scipy.special import log_ndtr
from scipy.integrate import quad

def H(r,s,m):
    # r² times 4π times the magnitude of the inward gradient.
    # Gaussian heat parameter t and y=r/sqrt(2*(s²+2t)).
    x=r/(sqrt(2)*s)
    a=m*r/2
    mode=min(sqrt(a),x)
    E=lambda y: y*y+m*m*(r*r/(4*y*y)-s*s/2)
    if m==0:return erf(x)-2*x*exp(-x*x)/sqrt(pi)
    e=E(mode)
    f=lambda y:y*y*exp(e-E(y)) if y>0 else 0.
    val,err=quad(f,0,x,points=[mode],epsabs=1e-13,epsrel=3e-13,limit=400)
    assert err<=3e-11*val
    return 4/sqrt(pi)*val*exp(-e)

def exact(r,s,m):
    # Analytic differentiated screened Gaussian convolution. Use log tail.
    z=m*s
    x=r/s
    A=exp(.5*z*z-m*r+log_ndtr(x-z))
    B=exp(.5*z*z+m*r+log_ndtr(-x-z))
    return (1+m*r)*A+(m*r-1)*B-sqrt(2/pi)*x*exp(-x*x/2)

def center(r,s,m,h):
    # Average positive gradient over [r-h,r+h].
    scale=H(r,s,m)
    return .5*scale*quad(lambda u:H(r+h*u,s,m)/scale*(r/(r+h*u))**2,-1,1,epsrel=1e-12)[0]

def bounds(r,s,m):
    x=r/s
    if r>m*s*s:
        leading=(1+m*r)*exp(.5*(m*s)**2-m*r)
        # Missing heat integral for 0<v<s². Increase the exponent linearly towards v=0 after inversion.
        # y>=x/sqrt(2). Let b=r²/(2s²), a=mr/2, y²=b+u.
        # y²+a²/y² - b - a²/b >= (1-a²/b²)u.
        b=x*x/2; c=1-(m*s*s/r)**2
        lost=2/sqrt(pi)*exp(-b)*(sqrt(b)/c+1/(2*sqrt(b)*c*c))
        return max(0,leading-lost),leading,lost/leading
    # Lower from dropping the Gaussian enhancement; upper from the linear tangent to that enhancement.
    pref=sqrt(2/pi)*r**3*exp(-x*x/2)/s**5
    return pref/(m*m+5/s**2),pref/(m*m-r*r/s**4),None

print('s r mu continuum_ratio centered_h1 centered_h0.5 centered_h0.25 relative_erfc_difference')
for s in [8,16]:
 for r in [64,128,160,240]:
    for m in [1/256,1/32,.125,.25,.5,1,2]:
        g=H(r,s,m);ref=H(r,s,0.)
        check=exact(r,s,m)/g-1
        assert abs(check)<2e-9
        ratios=[center(r,s,m,h)/center(r,s,0,h) for h in (1,.5,.25)]
        print(s,r,m,g/ref,*ratios,check)
        if r==160 and m==1:
            low,high,loss=bounds(r,s,m)
            assert low<=g*(1+1e-12) and high>=g*(1-1e-12)
            print('bounds 4pi*r²*g',s,low,high,'relative upper excess bound when applicable',loss)
            print('force',s,g/(4*pi*r*r),'point',161*exp(-160))
from scipy.optimize import brentq
for s in [8,16]:
    m=brentq(lambda u:H(160,s,u)/H(160,s,0)-.9,0,1/256,xtol=1e-15)
    print('critical mu for 90% at 160',s,m,1/m)
