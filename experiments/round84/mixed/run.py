from array import array
from pathlib import Path
import math,statistics,hashlib,json,sys,itertools
N=61*256
D=[4*math.pi*(1+.04*.20890894205034952)*.2*(j+30) for j in range(61)]
def read(name,L):
    d=array('d')
    with open(name,'rb') as f:
        d.fromfile(f,L)
        assert not f.read()
    if sys.byteorder!='little':d.byteswap()
    assert all(map(math.isfinite,d))
    return d
def rms(x):return math.sqrt(math.fsum(a*a for a in x)/len(x))
def diff(a,b):return [u-v for u,v in zip(a,b)]
def profile(a,t0,t1):
    return [D[j]*math.fsum(a[j+61*t] for t in range(t0,t1))/(t1-t0) for j in range(61)]
def score(obs,terms,tol):
    y=[math.fsum(k) for k in zip(*terms)]
    err=rms(diff(y,obs));sig=rms(obs)
    main=max(terms,key=rms)
    return dict(measured=sig,predicted=rms(y),absolute=err,relative=err/sig,limit=tol,passed=err<tol*sig,
                part_rms=[rms(z) for z in terms],single_error=[rms(diff(z,obs))/sig for z in terms],
                dominant_relative=rms(diff(main,obs))/sig,
                cancellation=sum(map(rms,terms))/rms(y),signed_mean=statistics.mean(obs),
                measured_profile=obs,predicted_profile=y)
def study(H,baseline,smaller,window):
    t0,t1=window
    raw={k:[profile(col,t0,t1) for col in rows] for k,rows in H.items()}
    out=dict(window=window)
    obs={}
    base={}
    for (q,amp),stream in smaller.items():
        start=-1 if amp in (0,3) else 0
        for b in range(start,3 if start==-1 else 1):
            values=stream[(b-start)*N*2+1:(b-start+1)*N*2:2]
            if b==-1:base[q,amp]=values
            else:
                ctrl=base[q,amp if amp==3 else 0]
                obs[q,b,amp]=profile(diff(values,ctrl),t0,t1)
    y=raw[0,0][0]
    out['neutral_limit']=rms(diff(y,profile(base[0,0],t0,t1)))
    out['neutral_source_half']=rms(diff(y,profile(base[0,3],t0,t1)))
    out['twin_max']=max(abs(a-b) for t in (0,1,2) for j in (3,4,5) for a,b in zip(raw[1,t][j],raw[4,t][j]))
    assert all(row[0]==y for row in raw.values())
    decisions=[]
    for (q,b,i),v in sorted(obs.items()):
        e=(.01,.005,.0025,.01)[i]
        terms=[[a*e*e for a in row] for row in raw[q,b][3:]]
        limit=(.1 if i in (1,2) else .15 if b==0 else .05)
        dec=dict(q=q,b=b,config=i,difference=False,**score(v,terms,limit))
        if i==3:dec['change_from_primary']=rms(diff(v,obs[q,b,0]))/rms(obs[q,b,0])
        decisions.append(dec)
        if q!=1:
            delta=[[e*e*(a-c) for a,c in zip(row,ref)] for row,ref in zip(raw[q,b][3:],raw[1,b][3:])]
            rec=dict(q=q,b=b,config=i,difference=True,**score(diff(v,obs[1,b,i]),delta,limit))
            if i==3:
                ref=diff(obs[q,b,0],obs[1,b,0])
                rec['change_from_primary']=rms(diff(diff(v,obs[1,b,i]),ref))/rms(ref)
            decisions.append(rec)
    out['cases']=decisions
    return out
def load():
    F=read('fields.bin',12*N*6);H={}
    for j,(q,b) in enumerate(itertools.product((0,1,2,4),range(3))):
        H[q,b]=[F[6*N*j+i:6*N*(j+1):6] for i in range(6)]
    B=read('baseline.bin',12*N*2)
    C={}
    for q in range(3):
        C[q,0]=B[8*N*q:8*N*(q+1)]
        for i in range(3):C[q,i+1]=read(f'q{q}_{i}.bin',(4 if i==2 else 1)*N*2)
    return H,B,C
if __name__=='__main__':
    for entry in Path('protocol.sha256').read_text().splitlines():
        h,f=entry.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
    data=load()
    out=[study(*data,w) for w in [(216,256),(216,232),(240,256)]]
    for g in out:
        print(g['window'],g['neutral_limit'],g['twin_max'])
        for i in range(4):
            z=[t for t in g['cases'] if t['config']==i]
            print(i,len(z),sum(t['passed'] for t in z),max(t['relative'] for t in z))
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
