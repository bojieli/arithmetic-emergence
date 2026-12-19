from pathlib import Path
import cmath,hashlib,json,math

def parse(path):
    data={}
    for line in path.read_text().splitlines():
        v=list(map(float,line.split()))
        assert len(v)==25 and all(map(math.isfinite,v))
        d,ext,k,no,R,shift,zero,phase,t,x,w,a,b,xp,yp,xn,yn,*p=v
        ref=complex(a,b)*cmath.exp(1j*phase)
        z=[2*complex(xp,yp)/ref,-2*complex(xn,yn)/ref]
        data[int(k),int(no),int(t)]=dict(x=x,w=w,pilot=abs(ref),z=z,p=p,shift=.2*shift,phase=phase,raw=v)
    return data
def blackout(times,flags):
    blocks=[]
    for t,flag in zip(times,flags):
        if not flag:continue
        if blocks and blocks[-1][1]==t-1:blocks[-1][1]=t
        else:blocks.append([t,t])
    return dict(count=sum(flags),longest=max([b-a+1 for a,b in blocks]+[0]),intervals=blocks)
def signs(times,q,no):
    both=[]
    for i in (0,1):
        z=[q[t][no*2+i] for t in times]
        phase=[cmath.phase(a) for a in z if a!=0]
        mean=sum(cmath.exp(1j*b) for b in phase)/len(phase)
        wrong=[a.real<=0 for a in z]
        weak=[a.real<=.25 or q[t][4]<.0004 for t,a in zip(times,z)]
        both.append(dict(sign=(1,-1)[i],wrong=blackout(times,wrong),weak=blackout(times,weak),
            flips=sum(a.real*b.real<0 for a,b in zip(z,z[1:])),zero=len(z)-len(phase),coherence=abs(mean),bias=cmath.phase(mean),
            rms=math.sqrt(sum(a*a for a in phase)/len(phase)),minimum=min(a.real for a in z)))
    return dict(signs=both,pair_weak=blackout(times,[min(a.real for a in q[t][2*no:2*no+2])<=.25 or q[t][4]<.0004 for t in times]),
        pair_wrong=blackout(times,[min(a.real for a in q[t][2*no:2*no+2])<=0 for t in times]))
def analyze(data,d,k):
    p0=data[k,0,0];q={};z={}
    for t in range(121):
        a,b=data[k,0,t],data[k,1,t]
        assert (a['x'],a['w'],a['pilot'])==(b['x'],b['w'],b['pilot'])
        q[t]=[*a['z'],*b['z'],a['pilot']]
        dx,dw=a['x']-p0['x'],a['w']-p0['w']
        dist=[math.hypot(math.remainder(j*dx,100),math.remainder(j*dw,100)) for j in (1,2)]
        allowed=min(dist)>10 and math.hypot(dist[0],p0['shift'])>10
        p,ctrl=a['p'],b['p']
        share=p[2]/p[0];gain=p[2]/p0['p'][0];ratio=p[2]/ctrl[2]
        physical=share>=.5 and gain>=.25 and share>2*max(p[4]/p[0],p[6]/p[0],ctrl[2]/ctrl[0])
        read=min(y.real for y in a['z'])>.25 and a['pilot']>=.0004
        z[t]=dict(eligible=allowed,physical=physical,strict=physical and ratio>2,joint=physical and ratio>2 and read,share=share,gain=gain,
            absolute_ratio=ratio,margin=min(y.real for y in a['z']),neutral=p[1]/(p[1]+p[0]),pilot=a['pilot'])
    obj=dict(axis=d,case=k)
    for name,period in [('all',range(121)),('late',range(96,121))]:
        times=[t for t in period if z[t]['eligible']]
        obj[name]=dict(wave=signs(period,q,0),blank=signs(period,q,1),samples=len(period),eligible=len(times),
            first=times[0],physical_fail=blackout(times,[not z[t]['physical'] for t in times]),
            strict_fail=blackout(times,[not z[t]['strict'] for t in times]),joint_fail=blackout(times,[not z[t]['joint'] for t in times]),
            minima={key:min(z[t][key] for t in times) for key in ('share','gain','absolute_ratio','margin','pilot')},
            max_neutral=max(z[t]['neutral'] for t in times))
    obj['records']=list(z.values())
    return obj
def flat(r):
    w=r['wave'];a=w['signs']
    return (w['pair_wrong']['count'],w['pair_weak']['count'],w['pair_weak']['longest'],sum(x['flips'] for x in a),round(min(x['coherence'] for x in a),5),r['eligible'],r['joint_fail']['count'],r['joint_fail']['longest'])
if __name__=='__main__':
    out=dict(sha256={},comparisons=[],runs=[])
    for d in range(3):
        p=Path(f'axis{d}_extended1.txt')
        if not p.exists():continue
        out['sha256'][p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
        data=parse(p);assert len(data)==484
        old=parse(Path('../../round56/window')/p)
        error=max(abs(a-b) for key,x in old.items() if key[0]<2 for a,b in zip(x['raw'],data[key]['raw']))
        assert error<1e-8
        out['comparisons'].append(dict(axis=d,max_abs=error))
        for k in range(2):
            obj=analyze(data,d,k)
            out['runs'].append(obj)
            print(d,k,flat(obj['all']),flat(obj['late']))
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
