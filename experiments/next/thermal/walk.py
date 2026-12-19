"""Autonomous lifted continuous-time walk, independent trajectory trials."""
from pathlib import Path
import math, json, random, statistics
if not __debug__: raise RuntimeError("Enable assertions")
def walk(B,m,N,seed):
    rng=random.Random(seed)
    step_bias=math.tanh(B/(2*m))
    p=(1+step_bias)/2
    # For positive B the unobstructed signed mean velocity is one period per unit time.
    # The unbiased control instead matches the B=6 activity at the same m.
    r=m/(step_bias or math.tanh(3/m))
    t=[];err=mono=at_target=zeros=reverse=0; fixed=[]
    for _ in range(N):
        x=0;elapsed=0.;stopped=False;back=False;read=False
        # Continue until both independent observation criteria on this path have been met.
        while not (read and stopped):
            elapsed+=rng.expovariate(r)
            if not read and elapsed>1.0:
                read=True;fixed.append(x/m)
                at_target+=x==m;zeros+=x%m==0
            x+= 1 if rng.random()<p else -1
            if x<0:back=True
            if not stopped and abs(x)==m:
                stopped=True;err+=x<0;t.append(elapsed)
                reverse+=back
    # For monotonicity, use a fresh group with exactly m events, no time control.
    mono=sum(all(rng.random()<p for __ in range(m)) for _ in range(N))
    e=1/(1+math.exp(B))
    pred_t=math.tanh(B/2) if B else m*m/r
    # For fixed time use a two-sided conditional Poisson sum over jump pairs.
    def prob(x):
        # x>=0
        if p==0:return 0
        return math.fsum(math.exp(-r+(x+j)*math.log(r*p)+j*math.log(r*(1-p))
                      -math.lgamma(x+j+1)-math.lgamma(j+1)) for j in range(int(3*r+100)))
    pa=prob(m)
    def check(n,q):
        assert abs(n-N*q)<=6*math.sqrt(N*q*(1-q))+1
    check(err,e);check(mono,p**m);check(at_target,pa)
    assert abs(statistics.mean(t)-pred_t)<6*statistics.stdev(t)/math.sqrt(N)
    assert abs(statistics.mean(fixed)-step_bias*r/m)<6*math.sqrt(r/N)/m
    phat=err/N;z=1.959963984540054
    center=(phat+z*z/(2*N))/(1+z*z/N)
    radius=z*math.sqrt(phat*(1-phat)/N+z*z/(4*N*N))/(1+z*z/N)
    row=dict(wilson95_error=[max(0,center-radius),min(1,center+radius)],B=B,m=m,rate=r,N=N,seed=seed,error_count=err,pred_error=e,
        no_backstep_count=mono,pred_no_backstep=p**m,ever_negative_before_exit=reverse,
        fixed_exact_count=at_target,pred_fixed_exact=pa,wrapped_zero_count=zeros,
        fixed_mean=statistics.mean(fixed),fixed_var=statistics.variance(fixed),pred_fixed_var=r/(m*m),
        exit_mean=statistics.mean(t),pred_exit_mean=pred_t,exit_sample_sd=statistics.stdev(t),
        exit_mean_bath_entropy=B*(1-2*err/N),unilateral_fpt_cv_squared=1/(m*step_bias) if B else None)
    return row
def main():
    rows=[walk(b,m,20000,381345+i) for i,(b,m) in enumerate([(0,4),(2,4),(6,1),(6,4),(6,16),(6,32),(12,4)])]
    for x in rows:
        print(*(x[k] for k in ['B','m','error_count','no_backstep_count','fixed_exact_count','pred_fixed_exact','fixed_mean','fixed_var','exit_mean','pred_exit_mean']))
    Path(__file__).with_name('walk.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
