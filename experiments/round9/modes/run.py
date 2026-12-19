"""Synthetic inference of periodicity from noisy rectangle phases."""
import math, random, json, bisect
from pathlib import Path
P=64
D=10
N=20000
seed=732059
tau=math.tau
fracs=sorted((k/p,p) for p in range(1,P+1) for k in range(p) if math.gcd(k,p)==1)+[(1.,1)]
def measure(p,k,sigma,r):
    # Square or nearly square loops of area 2**j, independent phase noise.
    return [(((2**j*k)%p)/p+r.gauss(0,sigma)/tau)%1 for j in range(D)]
def decode(y):
    x=y[0]
    for j,z in enumerate(y[1:],1):
        q=2**j
        x=(z+round(q*x-z))/q
    x%=1
    i=bisect.bisect_right(fracs,(x,math.inf))
    return min(fracs[i-1:i+1],key=lambda pair:abs(pair[0]-x))[1]
def experiment(sigma):
    r=random.Random(seed)
    counts=dict(single=0,repeat=0,independent=0,adjacent=0,difference=0,single_exact=0,independent_exact=0,any_single_den_error=0)
    for _ in range(N):
        p=r.randint(2,P)
        k=r.randrange(p)
        h=r.randrange(p)
        a,b,c,d=[measure(p,i,sigma,r) for i in [k,k,h,(k+1)%p]]
        da,dc,dd=map(decode,(a,c,d))
        vals=dict(single=da,repeat=decode([(x+math.remainder(y-x,1)/2)%1 for x,y in zip(a,b)]),
                  independent=math.lcm(da,dc),adjacent=math.lcm(da,dd),
                  difference=decode([(y-x)%1 for x,y in zip(a,d)]),
                  single_exact=p//math.gcd(p,k),independent_exact=p//math.gcd(p,k,h))
        for name,z in vals.items():counts[name]+=int(z==p)
        counts['any_single_den_error']+=int(da!=vals['single_exact'])
    return counts
out={'N':N,'seed':seed,'P':P,'loops_per_mode':D,'counts':[]}
for sigma in [0.,.03,.1,.2,.4]:
    rec=experiment(sigma)
    out['counts'].append(dict(sigma=sigma,**rec))
    print(sigma,rec)
    if sigma==0:
        assert rec['adjacent']==rec['difference']==N
        assert rec['single']==rec['single_exact']==rec['repeat']
        assert rec['independent']==rec['independent_exact']
out['exact_single']=sum(sum(math.gcd(p,k)==1 for k in range(p))/p for p in range(2,P+1))/(P-1)
out['exact_independent']=sum(sum(math.gcd(p,k,h)==1 for k in range(p) for h in range(p))/p**2 for p in range(2,P+1))/(P-1)
out['bounded_error_radians']=tau*2**(D-1)/(2*P*(P-1))
print(out['exact_single'],out['exact_independent'],out['bounded_error_radians'])
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
