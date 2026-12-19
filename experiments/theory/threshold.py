"""Finite-resolution check of the phase transition and sampling certificate."""
import cmath, math, random, json, pathlib
def wind(u):
    return round(math.fsum(cmath.phase(b/a) for a,b in zip(u,u[1:]+u[:1]))/math.tau)
def main():
    rng=random.Random(82401);tests=ok=cert=wrong_cert=wrong_uncert=0
    by_n={}
    for N in [8,16,32,64,128]:
        cnt=bad=0
        for j in range(1,100):
            if j==50:continue
            t=j/100
            for noise in [0,.01,.05,.12]:
                for rep in range(12):
                    start=rng.random()
                    u=[1-t+t*cmath.exp(1j*math.tau*(k+start)/N)+
                       noise*math.sqrt(rng.random())*cmath.exp(1j*math.tau*rng.random()) for k in range(N)]
                    correct=wind(u)==int(t>.5)
                    tests+=1;ok+=correct
                    # distance between the exact curve and the noisy polygon
                    safe=noise+t*(math.tau/N)**2/8 < abs(1-2*t)
                    if safe:
                        cert+=1;cnt+=1;wrong_cert+=not correct
                    else:wrong_uncert+=not correct;bad+=not correct
        by_n[N]=[cnt,bad]
    assert wrong_cert==0
    d=dict(tests=tests,ok=ok,cert=cert,wrong_cert=wrong_cert,wrong_uncert=wrong_uncert,by_n=by_n)
    print(d)
    pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n')
if __name__=='__main__':main()
