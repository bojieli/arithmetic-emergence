"""Replay locked pilot-gain forecast tests. No fitted parameters."""
from pathlib import Path
from gpu import configs,weights
import math,statistics,json,hashlib
P={(z['v'],z['i'],z['t']):z for z in json.loads(Path('predicted.json').read_text())}
big=.004;small=.00004
def load(path):
    out={}
    for l in Path(path).read_text().splitlines():
        row=tuple(map(float,l.split()))
        assert len(row)==19 and all(map(math.isfinite,row))
        i,k,v,eps,dt,t=row[:6];i=int(i)
        assert k==weights[i] and t in range(0,121,5)
        out.setdefault((v,eps,dt,i),[]).append(row)
    for rows in out.values():assert [r[5] for r in rows]==list(range(0,121,5))
    return out
def assess(key,R):
    v,eps,dt,i=key
    gain0=sum(R[0][7:9]);s0=sum(R[0][9:11]);H=R[0][6]
    Q=[];angle=0;last=math.atan2(R[0][15],R[0][14])
    for r in R:
        t=int(r[5]);A=sum(r[7:9]);B=sum(r[9:11])
        assert B>0 and 0<B/A<1+1e-9 and abs(B-sum(r[16:19]))<1e-9*B
        assert r[11]**2<=r[9]*r[10]*(1+1e-9)
        phase=math.atan2(r[15],r[14])
        angle+=math.remainder(phase-last,math.tau);last=phase
        x=angle*30/math.tau
        rec=dict(t=t,gain=A/gain0,harmonic_gain=B/s0,leakage=max(0.,1-B/A),energy_drift=(r[6]-H)/H,
                 aperture_fraction=r[13]/A,displacement=x,chirality=-2*r[11]/B,
                 axis_shares=[r[j]/B for j in (16,17,18)])
        if t and t%30==0:
            p=P[v,i,t]['gain'];rec.update(predicted=p,relative=abs(p/rec['gain']-1))
        Q.append(rec)
    # The centered nonlinear initial velocity is not a pure first harmonic.
    assert abs(R[0][9]/R[0][7]-1)<1e-9
    return dict(v=v,eps=eps,dt=dt,i=i,k=weights[i],G60=Q[12]['gain'],G120=Q[24]['gain'],ratio=Q[24]['gain']/Q[12]['gain'],
                leak60=max(z['leakage'] for z in Q[:13]),leak120=max(z['leakage'] for z in Q),
                drift=max(abs(z['energy_drift']) for z in Q),samples=Q)
def score(D):
    scenarios=[]
    for v,e in ((.35,big),(.35,small),(0.,small)):
        T=[D[v,e,.2,i] for i in range(9)]
        case=dict(v=v,eps=e,tests={},max_leak60=max(g['leak60'] for g in T),max_leak120=max(g['leak120'] for g in T),
                  max_drift=max(g['drift'] for g in T))
        for t in (30,60,90,120):
            rows=[g['samples'][t//5] for g in T]
            errs=[z['relative'] for z in rows];A=[z['gain'] for z in rows]
            med=statistics.median(errs);M=max(errs)
            rec=dict(median=med,worst=M,descending=all(x>y for x,y in zip(A,A[1:])),comparison=A[4]/A[6],
                     accuracy_ok=med<=.2 and M<=.5)
            if t==60:rec['pass']=rec['accuracy_ok'] and rec['descending'] and rec['comparison']>1.3
            case['tests'][str(t)]=rec
        scenarios.append(case)
        print(v,e,case['tests']['60'],case['tests']['120'])
    amp=[abs(D[.35,big,.2,i]['G60']/D[.35,small,.2,i]['G60']-1) for i in range(9)]
    half={str(i):abs(D[.35,small,.2,i]['G60']/D[.35,small,.1,i]['G60']-1) for i in (0,3,5,6,7)}
    growth=[D[.35,small,.2,i]['ratio'] for i in range(9)]
    tests=[g>2 if i<4 else g<1 if i in (6,7) else None for i,g in enumerate(growth)]
    return dict(groups=scenarios,amplitude_fractional=amp,half_step_fractional=half,amplitude_ok=max(amp)<=.1,
                half_step_ok=max(half.values())<=.1,growth=growth,growth_pass=tests,trials=list(D.values()))
if __name__=='__main__':
    for line in Path('forecasts.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    D=load('samples.txt')
    assert set(D)=={(v,e,dt,i) for i,k,v,e,dt,*_ in configs()} and len(D)==32
    for i in (0,3,5,6,7):
        assert D[.35,small,.2,i][0][5:]==D[.35,small,.1,i][0][5:]
    scored=score({k:assess(k,T) for k,T in D.items()})
    Path('results.json').write_text(json.dumps(scored,indent=1,allow_nan=False)+'\n')
