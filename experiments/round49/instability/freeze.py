"""Lock prospective horizon estimates from tangent trajectories before holdout."""
from pathlib import Path
import math,json,hashlib
root=Path(__file__).resolve().parent
def read(name):
    data={}
    for line in (root/name).read_text().splitlines():
        vals=list(map(float,line.split()))
        assert len(vals) in (21,24) and all(map(math.isfinite,vals))
        m,L,s,T,v,eps,d,t=vals[:8]
        sec,offset=vals[22:] if len(vals)==24 else (0,0)
        cfg=int(m),int(L),int(s),int(T),v,eps,int(d),int(sec),offset
        rows=data.setdefault(cfg,[])
        assert len(rows)==int(t)
        rows.append(vals[8:22])
    assert all(len(rows)==cfg[3]+1 for cfg,rows in data.items())
    return data
def horizons(rows):
    def hit(i,level):return next((t for t,x in enumerate(rows) if x[i]<level),None)
    return dict(half=hit(3,.5),p75=hit(3,.75),p90=hit(3,.9),weak=hit(7,.2))
def freeze():
    rows=read('tangent_history.txt')
    assert len(rows)==26
    holdout=[];pred=[]
    for cfg,r in rows.items():
        m,L,s,T,v,eps,d,sec,offset=cfg
        cfg2=[m,L,s,T,v,3e-5,d,0,0]
        holdout.append(' '.join(map(str,cfg2)))
        pred.append(dict(cfg=cfg2,thresholds=horizons(r),weights=[r[j][10]/r[0][10] for j in [240,480,720,960,1200]]))
    (root/'holdout.txt').write_text('\n'.join(holdout)+'\n')
    data=(json.dumps(pred,indent=2,allow_nan=False)+'\n').encode()
    (root/'predictions.json').write_bytes(data)
    print(hashlib.sha256(data).hexdigest())
if __name__=='__main__':freeze()
