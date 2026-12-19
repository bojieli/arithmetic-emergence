from run import cases
from math import tau,remainder
from pathlib import Path
import json
modes='full clock radiation neither near10 near20 conjugate'.split()
def phases(a):
    return sum(remainder(u[6]-v[6],tau) for u,v in zip(a,a[1:]))
def score(name):
    records={i:[]for i in range(-1,7)}
    for line in open(name+'.tsv'):
        z=list(map(float,line.split()))
        records[int(z[0])].append(z)
    a=records[-1]
    assert all(len(x)==81 for x in records.values())
    Q,E=a[0][8],a[0][12]
    out=dict(zTurn=a[-1][5],Q=Q,E=E,phaseTurn=phases(a),initial=a[0],intervention=a[-1],modes={})
    for i,mode in enumerate(modes):
        b=records[i]
        chargeSign=1 if i in (2,3,6) else -1
        end=b[-1]
        phaseSign=-1 if i==6 else 1
        report=dict(clockStateError=end[1],radiationStateError=end[2],radiationFraction=b[0][3],
            zFinal=end[5],phaseFinal=end[6],endVelocity=2*(end[5]-b[-2][5]),phaseReturn=phases(b),
            phaseTotalWithContinuousJoin=phases(a)+phases(b),maxCenterEchoError=max(abs(x[5]-y[5])for x,y in zip(a[::-1],b)),
            maxPhaseEchoError=max(abs(remainder(x[6]-phaseSign*y[6],tau)) for x,y in zip(a[::-1],b)),
            maxQError=max(abs(x[8]/Q-s) for block,s in ((a,1),(b,chargeSign))for x in block),
            minLocalCharge=min(x[9]/Q*s for block,s in ((a,1),(b,chargeSign))for x in block),
            maxEnergyError=max(abs(x[12]/E-1)for x in a+b),turnEnergyJump=(b[0][12]-a[-1][12])/E,
            finalEnergyError=end[12]/E-1,momentumBefore=a[-1][13],momentumAfter=b[0][13])
        assert report['maxQError']<1e-9 and abs(report['turnEnergyJump'])<1e-12
        if i in (0,6):
            assert max(report[k]for k in ('clockStateError','radiationStateError','maxCenterEchoError','maxPhaseEchoError'))<1e-9
        out['modes'][mode]=report
        print(name,mode,*[f'{report[k]:.6g}'for k in 'clockStateError radiationStateError zFinal maxCenterEchoError maxEnergyError maxQError phaseTotalWithContinuousJoin radiationFraction'.split()])
    return out
if __name__=='__main__':
    results={name:score(name)for name in cases}
    Path('results.json').write_text(json.dumps(results,indent=2)+'\n')
