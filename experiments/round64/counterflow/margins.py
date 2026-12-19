"""Signal-only aperture robustness at fixed pilot. External labels only used to score."""
import json,math
from pathlib import Path
from run import cosine

def thresholds(t):
    C,J,_,D=t['obs']
    assert abs(C)<=1+1e-10
    theta=math.acos(min(1,max(-1,C)))
    edges=[math.acos((cosine(k)+cosine(k+1))/2) for k in (0,1)]
    angular=math.sin(min(abs(theta-b) for b in edges))
    hand=abs(J) if t['pred']['temporal'] else 1
    # Distance to a nearest-template boundary in observable space.
    prototypes=[(cosine(k),cosine(k-1)) for k in range(5)]
    winner=t['pred']['pilot']
    p=prototypes[winner]
    def gap(q):
        return (math.dist((C,D),q)**2-math.dist((C,D),p)**2)/(2*math.dist(p,q))
    margin=min(gap(q) for j,q in enumerate(prototypes) if j!=winner)
    return dict(a=t['a'],b=t['b'],label=t['target'],temporal=t['pred']['temporal'],pilot=winner,
                temporal_distance=min(angular,hand),pilot_safe=margin/(2*math.sqrt(2)))
def evaluate(groups):
    out=[]
    for g in groups:
        cases=[thresholds(t) for t in g['trials']]
        def minimum(k,decoder):
            return min(t[k] if t[decoder]==t['label'] else 0 for t in cases)
        out.append(dict(axis=g['axis'],mode=g['mode'],temporal_radius=minimum('temporal_distance','temporal'),
                        pilot_lower_bound=minimum('pilot_safe','pilot'),cases=cases))
        print(g['axis'],g['mode'],'%.7g %.7g'%(out[-1]['temporal_radius'],out[-1]['pilot_lower_bound']))
    return out
if __name__=='__main__':
    result=evaluate(json.loads(Path('results.json').read_text()))
    Path('margins.json').write_text(json.dumps(result,indent=1)+'\n')
