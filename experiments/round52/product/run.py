"""Summarize archived R52 transport and conditional aggregate readout."""
from pathlib import Path
import math,hashlib,json
from gpu import configs,pairs,reps
import bands
def ideal(k):
    return tuple(1-math.cos(math.tau*min((k-j)%5,(j-k)%5)/5) for j in (0,1))
def decode(r,i,dim=2):
    if r[i]<=0:return -1,None
    x=[r[i+j+1]/(2*r[i]) for j in range(dim)]
    scores=sorted((math.dist(x,ideal(k)[:dim]),k) for k in range(5))
    return scores[0][1],(scores[1][0]-scores[0][0])/2
def read(filename,work):
    rows={}
    for line in Path(filename).read_text().splitlines():
        r=tuple(map(float,line.split()))
        assert len(r)==25 and all(map(math.isfinite,r))
        key=r[:10]
        assert key not in rows
        rows[key]=r
    assert set(rows)=={(*cfg[:9],t) for cfg in work for t in range(0,cfg[5]+1,10)}
    return rows
def unwrap(R,i,length):
    theta=[math.atan2(row[i+1],row[i]) for row in R]
    X=[0.]
    for a,b in zip(theta,theta[1:]):
        X.append(X[-1]+math.remainder(b-a,math.tau)*length/math.tau)
    return X
def evaluate(rows,kind,axis,M,T,d,v,eps,h=.2):
    def at(rep,t):return rows[kind,axis,M,*rep,T,d,v,eps,t]
    first=next(reps(kind))[1]
    R=[at(first,j) for j in range(0,T+1,10)]
    E=unwrap(R,21,M*h);A=unwrap(R,23,M*h)
    times=[]
    for i,row in enumerate(R):
        t=int(row[9])
        data={pair:at(rep,t) for pair,rep in reps(kind)}
        def hits(start,dim=2):
            vals={p:decode(r,start,dim) for p,r in data.items()}
            return sum(label==a*b%5 for (a,b),(label,margin) in vals.items()),min(margin or 0. for label,margin in vals.values())
        nh,margin=hits(15)
        entry=dict(time=t,tag_center=A[i],energy_center=E[i],tag_concentration=math.hypot(*row[23:25])/row[11],
                   energy_concentration=math.hypot(*row[21:23])/row[10],tag=row[11],energy=row[10],
                   tag_fraction=row[15]/row[11],energy_fraction=row[18]/row[10],tag_retention=row[15]/R[0][11],
                   origin_fraction=row[19]/row[11],energy_relative_change=row[10]/R[0][10]-1,
                   core_hits=nh,global_hits=hits(11)[0],single_hits=hits(15,1)[0],core_margin=margin,
                   worst_mean_difference=max(x[14] for x in data.values()))
        entry['transport_pass']=bool(t>0 and nh==25 and entry['tag_fraction']>.5 and entry['tag_retention']>.25 and abs(A[i]-v*t)<=.1*v*t)
        times.append(entry)
    return dict(kind=kind,axis='W' if axis else 'X',M=M,T=T,d=d,v=v,eps=eps,h=h,times=times)
def summarize(rows,h=.2):
    groups=sorted({(*k[:3],*k[5:9]) for k in rows})
    out=[]
    for keys in groups:
        g=evaluate(rows,*map(int,keys[:5]),*keys[5:],h)
        z=g['times'][-1]
        print('%d %s X=%.3f E=%.3f conc=%.3g tag=%.4g retained=%.4g energy=%.4g hits=%d/%d/%d margin=%.3g drift=%.3g %s'%(
            g['kind'],g['axis'],z['tag_center'],z['energy_center'],z['tag_concentration'],z['tag_fraction'],z['tag_retention'],z['energy_fraction'],
            z['core_hits'],z['global_hits'],z['single_hits'],z['core_margin'],max(abs(x['energy_relative_change']) for x in g['times']),z['transport_pass']))
        out.append(g)
    return out
def main():
    assert hashlib.sha256(Path('preregister.md').read_bytes()).hexdigest()==Path('preregister.sha256').read_text().split()[0]
    rows=read('samples.txt',configs())
    results=dict(bands=bands.result(),trials=summarize(rows))
    Path('results.json').write_text(json.dumps(results,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
