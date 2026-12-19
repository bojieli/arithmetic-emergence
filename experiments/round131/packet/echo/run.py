"""Score randomized records with an amplitude-gated angular receiver."""
from math import atan2,tau,floor,remainder,fsum
from pathlib import Path
from random import Random
import json,hashlib
def decode(d,x,y):
    return None if x*x+y*y<.04 else floor(d*atan2(y,x)/tau+.5)%d
def score(cases):
    n=len(cases);blank=sum(v['prediction'] is None for v in cases)
    won=sum(v['prediction']==v['expected'] for v in cases)
    return dict(n=n,correct=won,blank=blank,wrong=n-won-blank,minimum_resultant=min(v['strength'] for v in cases),max_angle_error=max(abs(v['error']) for v in cases))
def verify(path):
    cfg=json.loads(path.with_suffix('.json').read_text());d=cfg['d']
    moments={};rows={};A=[]
    for line in path.read_text().splitlines():
        v=line.split()
        if v[0]=='C':continue
        if v[0]=='I':
            moments[int(v[1])]=[complex(float(x),float(y)) for x,y in zip(v[5::2],v[6::2])]
            A.append(float(v[4]))
        if v[0]=='E':
            a,b,k,t=map(int,v[1:5]);rows[a,b,k]=complex(*map(float,v[7:9]));A.append(float(v[6]))
    assert len(moments)==7
    fraction=[]
    for h,(p,s) in enumerate([(1,2),(1,3),(2,3),(1,4),(3,4)],1):
        amp=moments[h][s-1].real
        attenuation=max(abs(moments[h][j])/abs(moments[0][j]) for j in range(s-1))
        fraction.append(dict(p=p,q=s,real=amp,expected_sign=(-1)**(p*s),passes=amp*(-1)**(p*s)>0,lower_max=attenuation))
    experiments={}
    for label in ('inverse','forward','ramp','negative','wait'):
        events=[]
        for a in range(d):
            for b in range(-(d//2),d-d//2):
                if label=='wait':z=moments[6][0]
                elif label=='negative':z=rows[a,-b,0]
                else:z=rows[a,b,('inverse','forward','ramp').index(label)]
                events.append((a,b,z.real,z.imag))
        Random(131).shuffle(events)
        preds=[decode(d,x,y) for _,_,x,y in events]
        scored=[]
        for (a,b,x,y),p in zip(events,preds):
            target=((-1 if label=='negative' else 1)*a*b)%d
            scored.append(dict(a=a,b=b,expected=target,prediction=p,strength=abs(complex(x,y)),error=remainder(d*atan2(y,x)/tau-target,d)))
        groups=dict(all=scored,nonzero=[v for v in scored if v['expected']],zero=[v for v in scored if not v['expected']],
                a0=[v for v in scored if not v['a']],b0=[v for v in scored if not v['b']])
        experiments[label]=dict(scores={k:score(vals) for k,vals in groups.items()},cases=scored)
    return dict(config=cfg,images=fraction,action_error=max(abs(v/A[0]-1) for v in A),experiments=experiments)
if __name__=='__main__':
    for m in ('protocol.sha256','flat.sha256'):
        for row in Path(m).read_text().splitlines():
            sha,name=row.split();assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha
    r={p.stem:verify(p) for p in sorted(Path().glob('*_*.txt'))}
    assert len(r)==7
    for name,v in r.items():
        print(name,v['action_error'])
        for k,q in v['experiments'].items():
            x=q['scores']['all'];y=q['scores']['nonzero'];print(k,x['correct'],x['blank'],x['wrong'],y['correct'],'/',y['n'],round(x['minimum_resultant'],4),round(x['max_angle_error'],4))
        print('fractions',[(a['passes'],round(a['real'],3),round(a['lower_max'],3)) for a in v['images']])
    Path('results.json').write_text(json.dumps(r,indent=1)+'\n')
