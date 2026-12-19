"""Apply four frozen decoders independently at every integration tick."""
from pathlib import Path
import cmath,math,json,hashlib
alpha,beta=1.040486321421889,.12808847908667786
names=('pilot','center_global_phase','global','blind')
def intervals(ticks,flags):
    blocks=[]
    for t,flag in zip(ticks,flags):
        if not flag:continue
        if blocks and blocks[-1][1]+1==t:blocks[-1][1]=t
        else:blocks.append([t,t])
    return dict(count=sum(flags),longest=max([b-a+1 for a,b in blocks]+[0]),ranges=blocks)
def read(path):
    data={};pre=[]
    for line in path.read_text().splitlines():
        if line.startswith('P '):
            _,i,a,b=line.split()
            assert int(i)==len(pre)-300
            pre.append(complex(float(a),float(b)))
        else:
            vals=list(map(float,line.split()))
            assert len(vals)==33 and all(map(math.isfinite,vals))
            k,b,t=map(int,[vals[2],vals[3],vals[8]])
            seq=data.setdefault((k,b),[])
            assert t==len(seq)
            seq.append(vals)
    assert len(pre)==300
    return data,pre
def comparison(data,d):
    result={}
    for folder,mult in [('round56/window',60),('round57/radius5',5)]:
        path=Path('../../')/folder/f'axis{d}_extended1.txt'
        n=0;err=0
        for line in path.read_text().splitlines():
            v=list(map(float,line.split()))
            k,b,t=map(int,[v[2],v[3],v[8]])
            if (k,b) not in data:continue
            y=data[k,b][t*5]
            error=max(abs(a-b) for a,b in zip(v[:8]+v[9:],y[:8]+y[9:25]))
            err=max(err,error);n+=1
        assert err<1e-7 and n==(88 if mult==60 else 484)
        result[folder]=dict(records=n,max_difference=err)
    return result
def unwrapped(sequence):
    phases=[cmath.phase(x) for x in sequence]
    accum=[phases[0]]
    for x,y in zip(phases,phases[1:]):accum.append(accum[-1]+math.remainder(y-x,math.tau))
    return accum
def projections(data,pre,blank):
    y={name:[] for name in names}
    for i,s in enumerate((1,-1)):
        C=[complex(*v[25+4*i:27+4*i]) for v in data]
        phase=unwrapped(C) if blank else unwrapped(pre+C)[len(pre):]
        for t,a in enumerate(data):
            local=complex(*a[13+2*i:15+2*i]);glob=complex(*a[27+4*i:29+4*i])
            pilot=complex(a[11],a[12])*cmath.exp(1j*a[7])
            angle=alpha*phase[t]+beta
            rot=cmath.exp(-1j*angle) if abs(C[t])>0 else 0
            adjusted=rot*cmath.exp(-1j*a[7])
            values=(2*s*local/pilot if pilot else 0j,s*local*adjusted,s*glob*adjusted,s*glob*rot)
            for name,z in zip(names,values):
                if i==0:y[name].append([])
                y[name][t].append(z)
    return y
def measure(ticks,values):
    per_sign=[]
    for i in range(2):
        z=[values[t][i] for t in ticks]
        norm=[q/abs(q) for q in z if q]
        avg=sum(norm)/len(norm) if norm else 0
        per_sign.append(dict(errors=intervals(ticks,[q.real<=0 for q in z]),flips=sum(a.real*b.real<0 for a,b in zip(z,z[1:])),
               bias=cmath.phase(avg),coherence=abs(avg),zeros=len(z)-len(norm),min_score=min(q.real for q in z),
               min_phase_projection=min((q.real for q in norm),default=0.)))
    return dict(signs=per_sign,pair=intervals(ticks,[min(x.real for x in values[t])<=0 for t in ticks]))
def analyze(d,k,data,pre):
    a,b=data[k,0],data[k,1]
    assert len(a)==len(b)==601
    z=projections(a,pre,False);blank=projections(b,pre,True)
    rows=[]
    for t,(p,q) in enumerate(zip(a,b)):
        R=p[4]
        assert p[9:13]==q[9:13] and R==5+k//2
        delta=[p[i]-a[0][i] for i in (9,10)]
        sep=lambda j:math.hypot(*(math.remainder(v*j,100) for v in delta))
        eligible=sep(1)>5+R and sep(2)>10
        share=p[19]/p[17];gain=p[19]/a[0][17];ratio=p[19]/q[19]
        rival=max(q[19]/q[17],p[21]/p[17],p[23]/p[17])
        physical=share>=.5 and gain>=.25 and share>2*rival and ratio>2
        pilot=abs(complex(p[11],p[12]))
        margin=min(x.real for x in z['pilot'][t]);weak=margin<=.25 or pilot<.0004
        rows.append(dict(t=t,eligible=eligible,physical=physical,weak=weak,passed=physical and not weak,share=share,gain=gain,ratio=ratio,margin=margin,blank_share=q[19]/q[17],pilot=pilot))
    obj=dict(axis=d,case=k,radius=a[0][4],phase=a[0][7])
    for key,period in [('all',range(601)),('late',range(480,601))]:
        ts=[t for t in period if rows[t]['eligible']]
        obj[key]=dict(ticks=len(period),eligible=len(ts),start=ts[0],wave={name:measure(period,z[name]) for name in names},
            blank={name:measure(period,blank[name]) for name in names},
            weak=intervals(period,[rows[t]['weak'] for t in period]),
            physical_fail=intervals(ts,[not rows[t]['physical'] for t in ts]),
            joint_fail=intervals(ts,[not rows[t]['passed'] for t in ts]),
            minima={f:min(rows[t][f] for t in ts) for f in ('share','gain','ratio','margin','pilot')})
    return obj
if __name__=='__main__':
    summary=dict(sha256={},checks=[],runs=[])
    for d in range(3):
        path=Path(f'axis{d}_extended1.txt')
        if not path.exists():continue
        summary['sha256'][path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
        data,pre=read(path);assert len(data)==8
        summary['checks'].append(comparison(data,d))
        for k in range(4):
            r=analyze(d,k,data,pre);summary['runs'].append(r)
            for key in ('all','late'):
                z=r[key]
                print(d,k,key,*[z['wave'][j]['pair']['count'] for j in names], 'weak',z['weak']['count'],'physical failures',z['physical_fail']['count'],'eligible',z['eligible'],'fails',z['joint_fail']['count'])
    Path('results.json').write_text(json.dumps(summary,indent=1,allow_nan=False)+'\n')
