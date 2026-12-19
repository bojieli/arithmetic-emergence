"""Score fixed relative-phase decoders using only aggregate observations."""
import math,cmath,json,hashlib
from pathlib import Path
from gpu import primary,domain,path,configs
assert hashlib.sha256(Path('preregister.md').read_bytes()).hexdigest()==Path('preregister.sha256').read_text().split()[0]
def phase_vector(row,analytic,B):
    index=14 if analytic else 12
    norm=math.sqrt(row[11]*row[16 if analytic else 10])
    c0,c1=row[index]/norm,row[index+1]/norm
    return complex(c0,(c1-math.cos(B)*c0)/math.sin(B))
def decode(signal,pilot,q,inv):
    return round(cmath.phase(signal*pilot.conjugate())*q/math.tau)*inv%q
def load(filename):
    D={}
    for line in Path(filename).read_text().splitlines():
        row=tuple(map(float,line.split()))
        assert len(row)==18 and all(map(math.isfinite,row))
        p,r,m,a,b=map(int,row[:5])
        q=p//math.gcd(p,r)
        key=p,r,row[5],row[6],path(a,b,p)%q
        assert key not in D
        D[key]=row
    return D
def evaluate(D,p,r,ratio,t,analytic):
    g=math.gcd(p,r);q=p//g;B=math.tau*r/p
    inv=pow(r//g,-1,q)
    signal=[phase_vector(D[p,r,ratio,t,j],analytic,B) for j in range(q)]
    pilot=[phase_vector(D[p,r,1,t,j],analytic,B) for j in range(q)]
    pred=[[decode(s,u,q,inv) for u in pilot] for s in signal]
    raw=[decode(s,1+0j,q,inv) for s in signal]
    full=quot=blind=raw_zero=wrong=independent=0
    max_error=0
    for a in domain(p):
        for b in domain(p):
            shift=path(a,b,p)
            for z in range(p):
                k=(shift+z)%q
                val=pred[k][z%q]
                no_pilot=raw[k]
                skew=pred[k][(z+1)%q]
                label=a*b%p
                full+=val==label;quot+=val==label%q
                blind+=no_pilot==label%q
                if not z:raw_zero+=no_pilot==label%q
                wrong+=skew==label%q
                independent+=g*pred[k].count(label%q)
                max_error=max(max_error,abs(math.remainder(cmath.phase(signal[k]*pilot[z%q].conjugate())-B*label,math.tau)))
    rho=min(map(abs,signal+pilot))
    noise=rho*math.sqrt((1-abs(math.cos(B)))/2)*math.sin(max(0,math.pi/q-max_error)/2)
    row=D[p,r,ratio,t,0]
    return dict(p=p,r=r,q=q,ratio=ratio,time=t,analytic=analytic,core_tag=row[10]/row[9],core_energy=row[17]/row[8],
       full=full,quotient=quot,N=p**3,success=full==p**3 and row[10]/row[9]>.5,
       quotient_success=quot==p**3 and row[10]/row[9]>.5,
       uncalibrated=blind/p**3,raw_aligned=raw_zero/p**2,wrong_by_one=wrong/p**3,
       independent=independent/p**4,max_phase_error=max_error,min_radius=rho,channel_error_strict_bound=noise)
def analyze():
    D=load('samples.txt')
    assert {row[:7] for row in D.values()}=={(*cfg,t) for cfg in configs() for t in range(0,721,120)}
    out=[]
    for p,r,ratio,t in sorted({key[:4] for key in D}):
        for analytic in (False,True):
            E=evaluate(D,p,r,ratio,t,analytic)
            if t==240:
                print('%2d %d %.1f %s core %.3f full %d/%d q %d aligned %.3g no-pilot %.3g skew %.3g indep %.3g margin %.4g'%(
                    p,r,ratio,'A' if analytic else 'M',E['core_tag'],E['full'],E['N'],E['quotient'],E['raw_aligned'],E['uncalibrated'],E['wrong_by_one'],E['independent'],E['channel_error_strict_bound']))
            out.append(E)
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':analyze()
