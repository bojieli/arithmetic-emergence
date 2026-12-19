"""Simulated bidirectional interferometry, dimensionless units. Python 3."""
import json
from math import remainder, pi, tau, sqrt
from random import Random
from pathlib import Path

N = 12000
SEED = 23017
def wrap(x):
    return remainder(x, tau)

def read(w, delta, area, offsets, d, asym, phi, noise, sigma):
    total = 0
    for i in range(6):
        t = delta/12 + asym[i] + offsets[(i+1)%6] - offsets[i]
        g = area*pi/12*2/6 + phi[i]
        assert d[i] > abs(delta/12 + asym[i])
        total += wrap(w*(d[i]+t)+g+sigma*noise[2*i])
        total -= wrap(w*(d[i]-t)-g+sigma*noise[2*i+1])
    return wrap(total)

def run(w, sigma, bound=pi, drift=0., null=False):
    rng = Random(SEED)
    def vec(r):
        return [rng.uniform(-r,r) for _ in range(6)]
    def centered(r):
        x = vec(r)
        return [a-sum(x)/6 for a in x]
    third = Random(SEED+1)
    flagged = 0
    time2 = phase2 = alias = correct = single = 0
    max_error = 0
    for k in range(N):
        area = 0 if null else k%12
        dt = rng.uniform(-bound,bound)
        args = (area, vec(100), [5+x for x in vec(1)], centered(.4), centered(2))
        y = []
        for j,f in enumerate((1,w)):
            noise = [rng.gauss(0,1) for _ in range(12)]
            t = dt+j*drift
            y.append(read(f,t,*args,noise,sigma))
            max_error = max(max_error,abs(wrap(y[-1]-f*t-area*pi/3-
                sigma*(sum(noise[::2])-sum(noise[1::2])))))
        fit = wrap(y[1]-y[0])/(w-1)
        phase = wrap(y[0]-fit)
        if w == 1.4:
            ymid = read(1.2,dt,*args,[third.gauss(0,1) for _ in range(12)],sigma)
            flagged += abs(wrap(ymid-phase-1.2*fit)) > max(1e-10,3*sqrt(18)*sigma)
        alias += abs(fit-dt) > pi/(w-1)
        time2 += (fit-dt)**2
        phase2 += wrap(phase-area*pi/3)**2
        correct += round(phase*3/pi)%6 == area%6
        single += round(y[0]*3/pi)%6 == area%6
    assert max_error < 1e-11
    return dict(second_frequency=w, edge_sigma=sigma, delay_bound=bound,
        second_delay_shift=drift, zero_area_only=null, time_rmse=sqrt(time2/N),
        circular_phase_rmse=sqrt(phase2/N), accuracy_mod6=correct/N,
        one_zero_delay_accuracy=single/N, wrong_branch=alias/N,
        midpoint_flagged=flagged/N if w == 1.4 else -1,
        ideal_time_sd=sqrt(24)*sigma/(w-1),
        ideal_phase_sd=sqrt(12*(1+w*w))*sigma/(w-1), max_identity_error=max_error)

if __name__ == '__main__':
    rows = [run(w,s) for w in (1.1,1.4) for s in (0,.01,.03,.1)]
    rows += [run(1.4,.01,12),run(1.4,.01,null=True),run(1.4,.01,drift=.2,null=True)]
    # A=3 and dt=-5pi/2 versus A=0 and dt=+5pi/2.
    for f in (1,1.4):
        assert abs(wrap(pi-f*5*pi)) < 1e-12
    assert rows[0]['accuracy_mod6']==rows[4]['accuracy_mod6']==1
    Path(__file__).with_name('results.json').write_text(json.dumps(
        dict(seed=SEED,trials_per_setting=N,rows=rows), indent=2)+'\n')
    for r in rows:
        print(*(round(v,5) for v in r.values()))
