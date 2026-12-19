from math import cos,sqrt,tau
from symcases import full,keys2
from gpu import keys
def random_at(x,y,plate,phase,key):
    u=((x+256)+512*(y+256)+262144*(2*phase+plate)+key)%2**32
    u=(u^(u>>16))*0x7feb352d%2**32
    u=(u^(u>>15))*0x846ca68b%2**32
    return ((u^(u>>16))+.5)/4294967296.
def mask(n,m,j,x,y,B):
    name,eps=full[m]
    r=y%5
    if m<22:
        if not m:return 0.,False
        u=random_at(x,y,B,j,keys[n])
        if name in ('delayB','stripeB','lateB','pinDelayB') and B or name in ('delayA','stripeA') and not B:
            if name=='lateB':return 0.,True
            if name=='pinDelayB':return 0.,r!=0 and u<.5
            if name.startswith('stripe'):return 0.,r in (1,4)
            return 0.,u<eps
        if name=='period':return (0,eps,eps,-eps,-eps)[r],False
        if name=='slope':return eps*y/25,False
        if name=='constant':return eps,False
        if name=='uniform':return eps*sqrt(3)*(2*u-1),False
        if name=='both' or name=='B' and B or name=='A' and not B or name=='pinned' and r:
            return (-eps if u<.5 else eps),False
        return 0.,False
    key=keys2[n];sign=1 if (y,x)>(0,0) else -1
    pair=random_at(sign*x,sign*y,B,j,key)
    if name in ('pairDelayA','pairDelayB','bothDelay'):
        if name=='bothDelay' and B:return 0.,r in (1,4)
        return 0.,(name=='bothDelay' or name.endswith('B')==bool(B)) and pair<eps
    if B and name in ('periodB','combined') and r:return (-eps if random_at(0,r,1,j,key)<.5 else eps),False
    if (x or y) and ((not B and name in ('oddA','evenA','combined')) or (B and name=='oddB')):
        return (-eps if pair<.5 else eps)*(1 if name=='evenA' else sign),False
    return 0.,False
def arrival(n,m,j,a):
    if a<0:return 0.
    h=.19671567867310397
    acc=0.
    for center in (-1,1):
        for x in range(center-1,center+2):
            for y in range(-1,2):
                delta,delayed=mask(n,m,j,x,y,0)
                if delayed:continue
                chi=(-1)**(x+y+5)
                acc-=center*(2-abs(x-center))*(2-abs(y))*chi*cos(tau*(5*a*x+y)/25+delta)
    return .8*h*h*acc/32
