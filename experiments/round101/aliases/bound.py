"""Exact coefficient bounds for the three-column contact experiment."""
from fractions import Fraction as F

freqs=(1,13,-11)
cols=(0,6,-6)
H=F(1,2000)*F(1,25)**5
noise=F(35,10**16)
cutoff=F(1,10**47)
def coefficients(d,k):
    for r,s in [(k+1,k),(k,k+1),(k+1,-k),(-k,k+1)]:
        if (r+2*s)%5!=0:continue
        m=((4+5*d)*r+3*s)//5
        if m%12 in (1,11):yield m

def prog(start,num):
    # Sum num terms and bound the rest with one term and a decreasing integral.
    x=start+60*num
    return sum(F(2,k*(k+1)) for k in range(start,x,60))+F(2,x*x)+F(1,30*x)

def universal():
    sets=[]
    for d in cols:
        a=[k for k in range(2,62) for m in coefficients(d,k)]
        sets.append(a)
        assert list(coefficients(d,1))==[1+2*d]
        for k in range(2,62):
            assert [m%12 for m in coefficients(d,k+60)]==[m%12 for m in coefficients(d,k)]
    assert sets[0]==sets[1]==sets[2]==[8,16,26,33,43,51,58,61]
    v=3*sum(prog(k,2) for k in sets[0])
    rho=F(141,1000)
    assert v<rho
    # Noise plus the change due to clipping the log in the contact update.
    e=F(121,1000)
    assert 2*(1250*noise+cutoff)**2<(H*e)**2
    assert 2*(1250*noise)**2<F(1,10**11)**2
    x=rho+e
    assert H*(1-x)>F(1,10**11)
    assert (1-x)/(1+x)>F(1,2)>x/(1-x)
    assert F(245,100)**2>6
    def arc(t):return t+t**3/(6*(1-t*t))
    assert 2*arc(v)<F(283,1000)
    assert (2*rho+F(245,100)*e)**2 < F(600,1000)**2*(1-x*x)
    return dict(classes=sets[0],weakest=float(H),alias_sum=float(v),noiseless_phase=float(2*arc(v)),
      raw_noise=float(noise),min_amp=float(H*(1-x)),min_ratio=float((1-x)/(1+x)),
      max_missing_ratio=float(x/(1-x)),max_noisy_phase=.6)
def fixed(L,K=601):
    assert L>=36 and L%12==0 and K%60==1
    errors=[F(0)]*3
    for d in cols:
        for k in range(2,K+1):
            for m in coefficients(d,k):
                for i,n in enumerate(freqs):
                    if (m-n)%L==0 or (m+n)%L==0:
                        errors[i]+=F(2,k*(k+1))
    tail=3*sum(prog(k+K-1,0) for k in [8,16,26,33,43,51,58,61])
    # The omitted terms share one total budget, and each contributes to at most one bin.
    def arc(t):return t+t**3/(6*(1-t*t))
    angle=2*arc(errors[0]+tail)+arc(errors[1])+arc(errors[2])
    # Since all arguments <.141, marginal phase cost at Z1 >=2, elsewhere <1.1.
    return dict(radii=list(map(float,errors)),tail=float(tail),angle=float(angle))
if __name__=='__main__':
 print(universal())
 for L in [36,48,60,84,132,216]:print(L,fixed(L))
