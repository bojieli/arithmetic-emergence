"""Decode held-out local writes and separate spatial capture from detectability."""
import math,json,cmath,hashlib
from pathlib import Path
def loadfile(path,axis,stage):
    pos={}
    period=100 if stage else 60
    for line in path.read_text().splitlines():
        vals=list(map(float,line.split()))
        assert len(vals)==25 and all(map(math.isfinite,vals))
        d,ext,k,blank,r,offset,zero,phase,t,x,w,a,b,xp,yp,xn,yn,*powers=vals
        assert d==axis and ext==stage
        src=complex(a,b)*cmath.exp(1j*phase)
        evidence=[2*s*(z/src).real for s,z in [(1,complex(xp,yp)),(-1,complex(xn,yn))]]
        record=pos.setdefault((int(k),int(blank)),dict(axis=axis,stage=stage,case=int(k),blank=int(blank),radius=int(r),displacement=.2*offset,zero=bool(zero),phase=phase,samples=[]))
        seq=record['samples']
        assert t==len(seq)*12
        if not seq:record['initial']=powers[0]
        initial=record['initial']; dx=x-seq[0]['x'] if seq else 0;dw=w-seq[0]['w'] if seq else 0
        sep=min(math.hypot(math.remainder(n*dx,period),math.remainder(n*dw,period)) for n in (1,2))
        z=dict(t=int(t),x=x,w=w,separation=sep,pilot=abs(src),signed=evidence,tag=powers[0],neutral=powers[1],
          gain=powers[0]/initial,neutral_share=powers[1]/(powers[0]+powers[1]),local_gain=powers[2]/initial,local_neutral_share=powers[3]/(powers[2]+powers[3]),
          moving=powers[2]/powers[0],fixed=powers[4]/powers[0],mirror=powers[6]/powers[0])
        seq.append(z)
    assert len(pos)==(6 if stage else 8)
    for (k,blank),r in pos.items():
        assert len(r['samples'])==(11 if stage else 6)
        if r['displacement']==0:assert max(abs(x-1) for x in r['samples'][0]['signed'])<1e-9
        r['read']=all(min(z['signed'])>.25 and z['pilot']>=.0004 for z in r['samples'][-3:])
    for (k,blank),r in pos.items():
        if blank:continue
        ctrl=pos[k,1]
        assert r['samples'][0]['tag']>0
        for z,q in zip(r['samples'][-3:],ctrl['samples'][-3:]):
            assert z['separation']>10 and z['moving']+z['fixed']+z['mirror']<=1+1e-10
            z['max_control']=max(z['fixed'],z['mirror'],q['moving'])
            z['physical']=z['moving']>=.5 and z['local_gain']>=.25 and z['moving']>2*z['max_control']
        r['physical']=all(z['physical'] for z in r['samples'][-3:])
        r['passed']=r['physical'] and r['read']
    return pos
def summarize(pos):
    rows=[]
    for (k,blank),r in pos.items():
        if blank:continue
        ctrl=pos[k,1]
        a=r['samples'][-3:];b=ctrl['samples'][-3:]
        z={f:r[f] for f in ('axis','stage','case','radius','phase','displacement','zero','physical','read','passed')}
        z.update(min_share=min(u['moving'] for u in a),min_local_gain=min(u['local_gain'] for u in a),
          min_signed=min(min(u['signed']) for u in a),max_neutral_share=max(u['neutral_share'] for u in a),
          min_pilot=min(u['pilot'] for u in a),min_separation=min(u['separation'] for u in a),
          max_stationary=max(u['fixed'] for u in a),max_mirror=max(u['mirror'] for u in a),
          max_blank=max(u['moving'] for u in b),max_blank_gain=max(u['local_gain'] for u in b),
          final_gain=a[-1]['gain'],final_blank_gain=b[-1]['gain'],blank_read=ctrl['read'])
        print(r['axis'],r['stage'],k,*[round(z[key],6) for key in ('min_share','min_local_gain','min_signed','max_blank','max_neutral_share','final_gain','final_blank_gain')],r['physical'],r['read'],r['passed'])
        rows.append(z)
    return rows
if __name__=='__main__':
    summary=[];raw=[];sha={};shared=[]
    for axis in range(3):
        allruns=[]
        for ext in (0,1):
            path=Path(f'axis{axis}_extended{ext}.txt')
            if not path.exists():continue
            sha[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
            x=loadfile(path,axis,ext)
            raw+=list(x.values())
            summary+=summarize(x)
            allruns.append(x)
        if len(allruns)==2:
            for no in (0,1):
                a,b=allruns[0][1,no],allruns[1][0,no]
                diff={k:max(abs(u[k]-v[k]) for u,v in zip(a['samples'],b['samples'])) for k in ('moving','gain','local_gain','pilot')}
                shared.append(dict(axis=axis,blank=no,difference=diff))
    Path('results.json').write_text(json.dumps(dict(sha=sha,summary=summary,overlap=shared,records=raw),indent=2,allow_nan=False)+'\n')
