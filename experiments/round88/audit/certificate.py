from math import isqrt
from fractions import Fraction as Q

def lengths(n,maximum):
    if n==0:
        yield from range(5,maximum+1)
        return
    for b in range(1,isqrt(n)+1):
        if n%b==0:
            if b>=5:yield b
            if n//b != b and n//b>=5:yield n//b

def alias(A):
    top=7*A+5+2+1
    e=[[Q(0),Q(0)] for _ in range(top+1)]
    for a in range(A+1):
        # Counter classes 1 and 3 modulo five exhaust all surviving terms.
        for p,freqs in ((5*a+1,[a+1,7*a+2]),(5*a+3,[a,7*a+5])):
            if p==1:continue
            v=Q(2,p*(p+1))
            for n in freqs:
                for j in [1,2]:
                    for k in [abs(n-j),n+j]:
                        for L in lengths(k,top):
                            e[L][j-1]+=v
    tail=Q(8,25*A)
    return [(u+tail,v+tail) for u,v in e[5:]]

def arcsin_bound(x):
    assert 0<=x<Q(1,2)
    return x+x**3/6+Q(3,40)*x**5/(1-x*x)

def certify():
    A=300
    bounds=alias(A)
    # No alias occurs past the last frequency + two. Non-aliased terms persist.
    result={}
    for noise in [Q(0), Q(1,2000000),Q(1,1000000),Q(1,500000)]:
        delta=4000*noise+Q(1,10**40)
        score=[2*arcsin_bound(a+delta)+arcsin_bound(b+delta) for a,b in bounds]
        worst=max(score)
        mag=Q(1,2000)*(1-max(max(pair) for pair in bounds)-delta)
        assert worst < Q(628,1000) and mag>Q(1,10000)
        result[str(noise)]={'A':A,'max_L':len(score)+4,'max_phase_bound':float(worst),
            'worst_L':score.index(worst)+5, 'min_magnitude_bound':float(mag)}
    return result
if __name__=='__main__': print(certify())
