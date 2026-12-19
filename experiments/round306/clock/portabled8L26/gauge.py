from math import tau,floor,sqrt
from cmath import exp
from random import Random
import json
from pathlib import Path
def phase(q):return exp(2j*tau*(q%5)/5)
def read(u):
    return .4*sum((x-u[0])*phase(-k)for k,x in enumerate(u))
def hop(vertex,direction,sign):
    x,y,w=vertex
    if direction==0:return (x+sign,y,w),0
    if direction==1:return (x,y+sign,w),sign*x
    return (x,y,w+sign),0
def main():
    rng=Random(209)
    defects=[0.]*7;count=0;labels=0;blank=0
    for a in range(5):
        for b in range(5):
            center=(a,b,0)
            rho={};gain={}
            def shift(p):
                if p not in rho:
                    rho[p]=rng.randrange(5);gain[p]=exp(1j*tau*rng.random())
                return rho[p]
            def trace(i,j,k,reverse):
                pos=center;alpha=0;beta=0;g=1.+0j
                shift(center)
                for direction in ((2,1,0) if reverse else (2,0,1)):
                    delta=(i,j,k)[direction]
                    for _ in range(abs(delta)):
                        q,inc=hop(pos,direction,1 if delta>0 else -1)
                        alpha+=inc
                        beta+=inc+shift(q)-shift(pos)
                        g*=phase(inc)*gain[pos]/gain[q]
                        pos=q
                return pos,alpha,beta,g
            for i in range(-4,5):
                for j in range(-4,5):
                    for k in (-3,0,4):
                        p,r,s,t=trace(i,j,k,False)
                        q,R,S,T=trace(i,j,k,True)
                        assert p==q and (r-R-i*j)%5==0 and (s-S-i*j)%5==0
                        x,y,w=p
                        v=complex(rng.uniform(-1,1),rng.uniform(-1,1))
                        m=rng.uniform(-80,80)
                        data=[m+(v*phase(z-x*y)).real for z in range(5)]
                        blank=max(blank,abs(read([m]*5)))
                        base=read(data);new=read([data[(z-shift(p))%5]for z in range(5)])
                        # z' = z + rho. The root Fourier coefficient picks up phase(-rho).
                        vals=[base-v*phase(-x*y),phase(r)*base-v*phase(-x*b),
                          phase(s)*new-phase(-shift(center))*phase(r)*base,
                          phase(S)*new-phase(-shift(center))*phase(R)*base,
                          t*gain[p]*base-gain[center]*phase(r)*base,
                          T*gain[p]*base-gain[center]*phase(R)*base,
                          phase(r)*base-phase(i*j)*phase(R)*base]
                        defects=[max(d,abs(z))for d,z in zip(defects,vals)]
                        count+=1
            chi=lambda i:1. if i%5==0 else (sqrt(5)-1)/4
            den=5*sum(chi(i)**2 for i in range(5))
            out=[sum(chi(j+s)*phase(s*i)*phase(-(a+i)*b)*chi(j+b)
                   for i in range(-2,3)for j in range(-2,3))/den for s in range(5)]
            assert max(range(5),key=lambda i:abs(out[i]))==b
            assert max(abs(z-(phase(-a*b)if i==b else 0))for i,z in enumerate(out))<1e-12
            labels+=1
    assert blank==0 and max(defects)<1e-12
    return dict(count=count,exact_shift_failures=0,ideal_recoveries=labels,blank=blank,
             maximum=dict(zip(('raw','analytic','mod_XY','mod_YX','unit_XY','unit_YX','product'),defects)))
if __name__=='__main__':
    ans=main();print(ans)
    Path('gauge.json').write_text(json.dumps(ans,indent=1)+'\n')
