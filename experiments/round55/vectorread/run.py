"""Archive scorer. No hidden labels are passed into the decoder."""
import json,hashlib,math
from pathlib import Path
from gpu import pairs,configs
from symmetry import verify,word
from shifts import verify as commutators
def cosine(k):return math.cos(math.tau*min(k%5,(-k)%5)/5)
def decode(c0,j,c1):
    nearest=min(range(3),key=lambda k:abs(cosine(k)-c0))
    routed=min(range(5),key=lambda k:math.hypot(cosine(k)-c0,cosine(k-1)-c1))
    handed=nearest if j>=0 else -nearest%5
    reverse=nearest if j<=0 else -nearest%5
    return dict(real_only=nearest,oriented=routed,temporal=handed,reversed=reverse)
def channel(r):
    scale=math.sqrt(r[7]*r[8])
    return [r[i]/scale for i in (9,10,11)]
def distance(R,axis,i):
    xyz=[]
    for j in range(3):
        angles=[math.atan2(r[i+2*j+1],r[i+2*j]) for r in R]
        disp=sum(math.remainder(b-a,math.tau) for a,b in zip(angles,angles[1:]))*30/math.tau
        xyz.append(disp)
    target=[21/(3**.5) if axis==3 else 21*(j==axis) for j in range(3)]
    return math.dist(xyz,target)
def analyze(D,axis,gap):
    cases=pairs if axis==0 or not gap else [(1,b) for b in range(-2,3)]
    labels={};pred={};details=[]
    for a,b in cases:
        j=word(a,b);j=j-5 if j>2 else j
        key=axis,a if gap else 1,b if gap else j,gap
        R=D[key];r=R[-1]
        c0,J,c1=channel(r)
        prediction=decode(c0,J,c1)
        ref_error=distance(R,axis,17);sig_error=distance(R,axis,23)
        ref_ok=ref_error<=2.1 and r[7]/r[5]>.5 and r[7]/R[0][5]>.25
        sig_ok=sig_error<=2.1 and r[8]/r[6]>.5 and r[8]/R[0][6]>.25
        details.append(dict(a=a,b=b,c0=c0,J=J,c1=c1,output=prediction,
                 reference_ok=ref_ok,signal_ok=sig_ok,reference_error=ref_error,signal_error=sig_error,
                 signal_fraction=r[8]/r[6],signal_retention=r[8]/R[0][6],
                 mean_difference=r[16],tag_ratio=r[6]/r[5],channels21=channel(R[3])))
        pred[a,b]=prediction
        labels[a,b]=a*b%5
    hits={k:sum(pred[p][k]==labels[p] for p in pred) for k in ('real_only','oriented','temporal','reversed')}
    scores=dict(axis=axis,gap=gap,n=len(cases),hits=hits,
       reference_ok=sum(r['reference_ok'] for r in details),signal_ok=sum(r['signal_ok'] for r in details),
       min_nonzero_abs_J=min(abs(r['J']) for r in details if r['a']*r['b']),
       max_mean_difference=max(r['mean_difference'] for r in details),trials=details)
    scores['temporal_success']=len(cases)==scores['reference_ok']==scores['signal_ok']==hits['temporal']
    print(axis,gap,hits,scores['reference_ok'],scores['signal_ok'],scores['min_nonzero_abs_J'],scores['max_mean_difference'])
    return scores
def load(name):
    D={}
    for line in Path(name).read_text().splitlines():
        r=list(map(float,line.split()))
        assert len(r)==32 and all(map(math.isfinite,r))
        D.setdefault(tuple(map(int,r[:4])),[]).append(r)
    for key,R in D.items():
        assert [r[4] for r in R]==[0,10,20,21,30,40,50,60]
        if not key[3]:
            assert max(r[16] for r in R)<1e-20
            assert max(abs(r[6]/r[5]-1) for r in R)<1e-10
    return D
if __name__=='__main__':
    assert hashlib.sha256(Path('preregister.md').read_bytes()).hexdigest()==Path('preregister.sha256').read_text().split()[0]
    D=load('samples.txt')
    assert set(D)=={cfg[:4] for cfg in configs()}
    out=dict(symmetry=verify(),commutators=commutators(),groups=[analyze(D,axis,gap) for gap in (0,1) for axis in (0,3)])
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
