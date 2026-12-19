"""Bound total time above one-half under free, positive, radial KG."""
from radial import *
def J(x):return R/2-sin(2*x*R)/(4*x)
def speed0(x):return c2*x/hypot(mass,speed*x)
def limit(n):
    best=0.;upper=0.;pbest=None
    for j in range(n):
        a=j*cut/n;b=(j+1)*cut/n
        # sin²(pr) ≤ (pr)² and |J'(p)| ≤ R²/2.
        t=4*R**3*b*hypot(mass,speed*b)/(3*c2)
        v=4*J(b)/speed0(b)
        if a:
            t=min(t,4*(J(b)+(b-a)*R*R/2)/speed0(a))
        upper=max(upper,t)
        if v>best:best=v;pbest=b
    return dict(subdivisions=n,best_sample=best,p=pbest,upper=upper,half_time_limit=2*upper)
if __name__=='__main__':
    out=[limit(n)for n in (100,1000,10000,100000)]
    print(out)
    Path('bound.json').write_text(json.dumps(out,indent=1)+'\n')
