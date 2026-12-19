"""Analyze saved device output, verify job coverage and compare direct CPU replay."""
import hashlib,tempfile,subprocess,json,math
from pathlib import Path
import gpu,extra,neighbors
root=Path(__file__).resolve().parent
def parse(text):
    rows={}
    for line in text.splitlines():
        t=line.split();cfg=tuple(int(v) for v in t[:8])+(float(t[8]),)
        j=int(t[9]);values=list(map(float,t[10:]))
        assert len(values)==10 and all(map(math.isfinite,values))
        seq=rows.setdefault(cfg,[])
        assert j==2*len(seq)
        seq.append(values)
    return rows
def compare(a,b):
    assert len(a)==len(b)
    return max(abs(x-y) for row,other in zip(a,b) for x,y in zip(row,other))
def center(row):return [x/row[0] for x in row[1:4]]
def delta(a,b):return math.dist(center(a),center(b))
def main():
    rows={};checksums={};runs=[];sites=0;count=0
    for name,module in [('samples.txt',gpu),('extra.txt',extra),('neighbors.txt',neighbors)]:
        data=(root/name).read_bytes()
        checksums[name]=hashlib.sha256(data).hexdigest()
        cases=parse(data.decode())
        assert list(cases)==list(module.configs())
        for cfg,rr in cases.items():
            m,n,p,r,c,ax,d,T,eps=cfg
            assert len(rr)==T//2+1
            sites+=m*m*n*p*d*T
            count+=1
            if cfg in rows:assert compare(rr,rows[cfg])<1e-10
            rows[cfg]=rr
    cpu_cfg=list(rows)[:4]
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'wave'
        subprocess.run(['c++','-x','c++','-O3','-std=c++17',str(root/'wave.cu'),'-o',exe],check=True)
        buf=subprocess.check_output([exe],text=True,input=''.join(' '.join(map(str,c))+'\n' for c in cpu_cfg),stderr=subprocess.DEVNULL)
    err=max(compare(rr,rows[k]) for k,rr in parse(buf).items())
    assert err<1e-9
    for cfg,rr in rows.items():
        m,n,p,r,c,ax,d,T,eps=cfg
        runs.append(dict(config=cfg,sites=m*m*n*p,period=p//math.gcd(p,r),loop_period=p//math.gcd(p,c*r),
                         final=center(rr[-1]),final_higher_ratio=rr[-1][6]/rr[-1][0],centers=[center(t) for t in rr]))
    def get(p,r,c,ax=0,d=5,T=32,eps=.08,m=80):
        return rows[m,m+1,p,r,c,ax,d,T,eps]
    repeats=[compare(get(5,1,1,ax),get(p,p//5,1,ax)) for p in [10,20,40,80] for ax in [0,2]]
    repeats.extend(compare(get(5,1,1,m=160),get(p,p//5,1,m=160)) for p in [40,80,160])
    hidden=[compare(get(p,p//5,1),get(p,p//5,6)) for p in [20,80]]
    assert max(repeats+hidden)<1e-9
    sign=[max(abs(x+y) for x,y in zip([center(row)[1] for row in get(p,1,1)],[center(row)[1] for row in get(p,-1,1)])) for p in [20,80]]
    assert max(sign)<1e-8
    for p in [5,40,80]:
        print('step',p,[center(get(p,1,1,d=d,T=(32 if d==5 else 40))[16]) for d in [5,10,20]])
    for p in [5,10,20,40,80]:
        print('sampling',p,[delta(get(p,1,p//5,d=10,T=40,eps=a)[-1],get(5,1,1,d=10,T=40,eps=a)[-1]) for a in [.01,.25]])
    print('replay',err,count,len(rows),sites,max(repeats),hidden,sign)
    (root/'results.json').write_text(json.dumps(dict(sha=checksums,steps=sites,executions=count,max_cpu_absolute_error=err,
        repeats=repeats,blind=hidden,sign_error=sign,runs=runs),indent=1)+'\n')
if __name__=='__main__':main()
