from pathlib import Path
from math import log,fsum,isfinite
import json,hashlib
def f(x):return x*(-1+.1*log(max(1e-100,x*x)))
def evaluate(name):
    records=[list(map(float,line.split())) for line in Path(name+'.txt').read_text().splitlines()]
    c=json.loads(Path(name+'.json').read_text())
    assert c==json.loads(Path('../'+name+'.json').read_text())
    assert len(records)==1601
    original=[list(map(float,line.split())) for line in Path('../'+name+'.txt').read_text().splitlines()]
    error=max(abs(row[i]-records[int(row[1])][k]) for row in original for i,k in [(15,3),(16,4),(17,5),(18,6),(20,9),(19,10)])
    g=c['gamma'];sign=1 if g>0 else -1
    keys=('direct','uniform','spatial','counter')
    prev=cur=[0.]*4
    snaps=[]
    defects=[];forces=[];e=[1.,1.]
    for j,row in enumerate(records):
        _,tick,B,X,X2,raw,weighted,Fn,Fu,peak,peakmean=row
        assert int(tick)==j and weighted>0 and all(map(isfinite,row))
        a=-.8+.2*log(abs(B))
        e.append((2+.04*a)*e[-1]-e[-2])
        unif=.5*(f(B+X)+f(-B+X))
        force=[g*weighted,unif-a*X,Fn-unif,Fu-Fn]
        assert abs(X)<abs(B)
        if abs(X)>1e-3:assert X*force[1]<=1e-12
        total=fsum(cur)
        defects.append(abs(total-X))
        if 0<j<1600:
            forces.append(abs((records[j+1][3]-2*X+records[j-1][3])/.04-(Fu+g*weighted)))
        snaps.append(dict(tick=j,x=X,reconstructed=total,components=dict(zip(keys,cur)),force=dict(zip(keys,force))))
        prev,cur=cur,[(2+.04*a)*x-y+.04*t for x,y,t in zip(cur,prev,force)]
    trough=min(range(700,1101),key=lambda n:sign*snaps[n]['x'])
    item=snaps[trough]
    v=item['components']
    first=next((x['tick'] for x in snaps if x['tick']>0 and sign*x['x']<0),None)
    hold=sign*(v['direct']+v['uniform']+v['spatial'])<0 if sign*item['x']<0 else None
    assert min(e)>0
    gains=[sign*v['components']['direct']/e[i+1] for i,v in enumerate(snaps)]
    assert all(p<q for p,q in zip(gains,gains[1:]))
    record_min=min(range(1,1601),key=lambda j:sign*snaps[j]['x'])
    return dict(first_negative=first,tangent_min=min(e),tangent_max=max(e),full_signed_min=snaps[record_min],window_minimum=item,window_boundary=trough in (700,1100),forecast=hold,
          max_shared_difference=error,max_reconstruction=max(defects),max_force_defect=max(forces),smallest_signed_direct=min(sign*x['components']['direct'] for x in snaps[1:]),
          max_peak=max(x[9] for x in records),max_signed_mean=max(sign*x['x'] for x in snaps),
          snapshots={j:snaps[j] for j in (0,1,16,64,128,200,400,600,800,1000,1200,1400,1600)})
if __name__=='__main__':
    for s in Path('protocol.sha256').read_text().splitlines():
        d,fname=s.split();assert hashlib.sha256(Path(fname).read_bytes()).hexdigest()==d
    d={}
    for p in sorted(Path('.').glob('e320*.txt')):
        v=evaluate(p.stem);d[p.stem]=v
        print(p.stem,v['first_negative'],v['window_minimum'],v['max_reconstruction'],v['max_shared_difference'])
    assert all(k in d for k in ('e320_95_1','e320_60_1'))
    Path('results.json').write_text(json.dumps(d,indent=1,allow_nan=False)+'\n')
