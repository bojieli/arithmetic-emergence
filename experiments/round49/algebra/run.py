"""Reproduce detector scoring from the archive. Uses no GPU or external packages."""
import math,json,hashlib
from pathlib import Path
from gpu import configs,pairs,representatives,word
assert hashlib.sha256(Path('preregister.md').read_bytes()).hexdigest()==Path('preregister.sha256').read_text().split()[0]
def template(k):
    return tuple(1-math.cos(2*math.pi*((k-j)%5 if (k-j)%5<=2 else 5-(k-j)%5)/5) for j in (0,1))
def predict(A):
    return min(range(5),key=lambda k:math.dist(A,template(k)[:len(A)]))
def channels(row,local):
    i=14 if local else 10
    return tuple(row[j]/(2*row[i]) for j in (i+1,i+2))
def score(pred):
    hits=[0]*5; N=[0]*5
    for (a,b),val in pred.items():
        k=a*b%5
        N[k]+=1;hits[k]+=int(k==val)
    return dict(hits=sum(hits),recall=[j/n for j,n in zip(hits,N)],outputs=list(pred.values()))
def analyze():
    D={}
    for line in Path('samples.txt').read_text().splitlines():
        r=tuple(map(float,line.split()))
        assert len(r)==18 and all(map(math.isfinite,r)) and r[:7] not in D
        D[r[:7]]=r
    assert set(D)=={(*key,t) for key in configs() for t in range(0,1201,120)}
    for a in (-123,-41,28,357):
        for b in (-97,-30,31,102):
            for x in range(20):assert word(x,a,b,1)==a*b%5
    groups=sorted({(g,v,c,d,t) for g,_,_,v,c,d,t in D})
    results=[]
    for g,v,c,d,t in groups:
        R={ab:D[g,*rep,v,c,d,t] for ab,rep in representatives(g)}
        U=next(iter(R.values()))
        def classify(local,both=True):
            obs={ab:channels(r,local)[:(2 if both else 1)] for ab,r in R.items()}
            predictions={ab:predict(A) for ab,A in obs.items()}
            return score(predictions)
        report=dict(twist=g,speed=v,ratio=c,d=d,time=t,reference_center=U[7],
                    reference_fraction=U[14]/U[10],reference_energy_fraction=U[17]/U[8],
                    reference_tag=U[10],core=classify(True),whole=classify(False),single=classify(True,False),
                    peak_relative_energy_difference=max(abs(r[9]/r[8]-1) for r in R.values()),
                    peak_aggregate_difference_squared=max(r[13] for r in R.values()),
                    max_core_template_error=max(math.dist(channels(r,True),template(a*b%5)) for (a,b),r in R.items()))
        if abs(g)==1 and c==1:
            assert report['peak_relative_energy_difference']<1e-12
            assert report['peak_aggregate_difference_squared']<1e-20
        if t in (240,720,1200):
            print('%2d %.1f %.2f %d %4d C=%d W=%d S=%d frac=%.4g err=%.4g'%(g,v,c,d,t,*[report[k]['hits'] for k in ('core','whole','single')],report['reference_fraction'],report['max_core_template_error']))
        results.append(report)
    P=next(x for x in results if tuple(x[k] for k in ('twist','speed','ratio','d','time'))==(1,.4,1,20,240))
    Path('results.json').write_text(json.dumps(dict(primary_pass=P['core']['hits']==25 and P['reference_fraction']>.5,
         pair_order=pairs,aggregate_blind_constant_prediction=score(dict.fromkeys(pairs,0)),results=results),indent=1,allow_nan=False)+'\n')
if __name__=='__main__':analyze()
