"""Analyze primary and extended archives. No remote execution."""
from pathlib import Path
from itertools import product
import math,hashlib,json
import gpu,extra
pairs=list(product(range(-2,3),repeat=2))
def step(x,z,j,d):
    a=(j+1)%3;b=(j+2)%3
    z[a]=(z[a]+3*d*x[b])%5
    z[b]=(z[b]-3*d*x[a])%5
    x[j]=(x[j]+d)%5
def message(a,b,initial):
    x=list(initial);z=[0]*3
    for i in range(3):
        j=(i+1)%3;k=(i+2)%3
        for axis,n in ((j,a),(k,b),(j,-a),(k,-b)):
            for _ in range(abs(n)):step(x,z,axis,1 if n>0 else -1)
    assert tuple(x)==initial and len(set(z))==1
    return z[0]
def verify():
    for x in product(range(5),repeat=3):
        for a,b in pairs:assert message(a,b,x)==a*b%5
        for j in range(3):
            y=list(x);z=[0]*3;step(y,z,j,1);step(y,z,j,-1)
            assert tuple(y)==x and z==[0]*3
    for name in ('preregister','extension'):
        assert hashlib.sha256(Path(name+'.md').read_bytes()).hexdigest()==Path(name+'.sha256').read_text().split()[0]
def score(row):
    # Central equivariance gives D(k)=D(−k) for real autocorrelation.
    D=(0.,row[11]/(2*row[10]),row[12]/(2*row[10]))
    def read(j):return D[min(j%5,(-j)%5)]
    def ideal(j):return 1-math.cos(math.tau*min(j%5,(-j)%5)/5)
    observations={p:[read(message(*p,(0,0,0))-j) for j in range(2)] for p in pairs}
    answers={};margins=[]
    for pair,obs in observations.items():
        z=sorted((math.dist(obs,[ideal(k-j) for j in range(2)]),k) for k in range(5))
        answers[pair]=z[0][1];margins.append((z[1][0]-z[0][0])/2)
    return sum(v==a*b%5 for (a,b),v in answers.items()),min(margins)
def load(name,work):
    rows={}
    for line in Path(name).read_text().splitlines():
        r=list(map(float,line.split()))
        assert len(r)==27 and all(map(math.isfinite,r))
        rows.setdefault(tuple(map(int,r[:6])),[]).append(r)
    assert set(rows)=={x[:6] for x in work}
    return rows
def analyze(name,work):
    rows=load(name,work)
    out=[]
    for key,R in rows.items():
        dual,axis,mix,duration,d,L=key
        assert [r[6] for r in R]==list(range(0,duration+1,10))
        traj=[];center=[0.]*3;previous=None
        for r in R:
            t=r[6]
            phase=[math.atan2(r[20+2*j],r[19+2*j]) for j in range(3)]
            if previous:center=[c+L*math.remainder(a-b,math.tau)/math.tau for a,b,c in zip(phase,previous,center)]
            previous=phase
            target=[t*.35*(1/math.sqrt(3) if axis==3 else (int(j<2)/math.sqrt(2) if axis==4 else int(axis==j))) for j in range(3)]
            error=math.dist(center,target)
            hits,margin=score(r)
            frac=r[10]/r[8];ret=r[10]/R[0][8]
            modes=[x/r[8] for x in r[13:16]]
            apertures=[r[16+j]/r[13+j] if modes[j]>1e-10 else None for j in range(3)]
            entry=dict(t=t,target=target,center=center,error=error,min_concentration=min(math.hypot(r[19+2*j],r[20+2*j])/r[8] for j in range(3)),
                   hits=hits,margin=margin,tag_fraction=frac,retention=ret,tag_power=r[8],energy_fraction=r[9]/r[7],energy_change=r[7]/R[0][7]-1,
                   mode_shares=modes,aperture_by_mode=apertures,other_fraction=1-sum(modes),
                   success=hits==25 and frac>.5 and ret>.25 and t>0 and error<=.035*t)
            traj.append(entry)
            if t in (60,180):
                print('%d %d %d %3d d%2d L%d frac %.5g ret %.4g err %.4g modes %.4g margin %.4g hits %d %s'%(dual,axis,mix,t,d,L,frac,ret,error,sum(modes),margin,hits,entry['success']))
        out.append(dict(dual=dual,axis=axis,mix=mix,d=d,L=L,times=traj))
    return out
if __name__=='__main__':
    verify()
    out=dict(primary=analyze('samples.txt',gpu.configs()),larger=analyze('extra.txt',extra.configs()))
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
