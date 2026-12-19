"""Dimensionless driven phase experiment. Python standard library."""
import math, random, json
from pathlib import Path
if not __debug__:raise RuntimeError('enable assertions')
def relax(q,t):
    # exact undriven flow with its branch retained
    j=math.floor(q+.5)
    return j+math.atan(math.tan(math.pi*(q-j))*math.exp(-math.tau*t))/math.pi
def kick(q,F,T,wait,steps):
    h=T/steps
    for _ in range(steps):
        v=F-math.sin(math.tau*q)
        q+=h*(F-math.sin(math.tau*(q+h*v/2)))
    return relax(q,wait)
def score(family,steps):
    rng=random.Random(4421); results=[]
    for trial in range(256):
        a=rng.randrange(2,10);b=rng.randrange(2,10)
        q0=rng.uniform(-.12,.12)
        seq=[]
        for j in range(a+b):
            F=rng.uniform(1.46,1.54)
            T=rng.uniform(.84,.94)
            pause=rng.uniform(.7,1.1)
            if family=='short':T*=.40
            elif family=='drift':T*=1.44
            elif family=='no_reset':pause=0; T*=1.25
            elif family=='reset_matched':T*=1.25
            elif family=='blocked':F*=.55
            seq.append((F,T,pause))
        def apply(q,s):
            good=True
            for pulse in s:
                prev=round(q)
                q=kick(q,*pulse,steps)
                good &= round(q)==prev+1
            return q,good
        A,B=seq[:a],seq[a:]
        u,ua=apply(q0,A);v,vb=apply(q0,B)
        w,wb=apply(u,B);z,za=apply(v,A)
        results.append((int(round(w)==a+b),int(round(w)==round(u)+round(v)),
            int(round(z)==round(w)),int(ua and vb and wb and za),round(w),abs(w-round(w))))
    return dict(zip(['correct','additive_split','commuting_readout','every_step','mean_wells','max_residual'],
                  [sum(x) if i<4 else sum(x)/len(x) if i==4 else max(x) for i,x in enumerate(zip(*results))]))
def main():
    # Calibrate the unit pulse on one trial only, before held-out trials.
    assert round(kick(0,1.5,.89,1,128))==1
    out={f:{str(n):score(f,n) for n in (64,128)} for f in ['standard','short','blocked','drift','reset_matched','no_reset']}
    assert out['standard']['128']['every_step']==256
    assert out['blocked']['128']['correct']==0
    Path(__file__).with_name('pulses.json').write_text(json.dumps(out,indent=2)+'\n')
    for f,r in out.items():print(f,r['128'],r['64']['correct'])
if __name__=='__main__':main()
