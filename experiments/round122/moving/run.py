"""Three-dimensional affine-limit packets. Requires Python 3 and C++17 only."""
import json,subprocess,tempfile,os,math
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).parent
scales=[8,16,32,64]
jobs=[(m,r,-1,0,0,0) for m in scales for r in range(1,13)]
jobs.extend((m,r,d,k,11,int((m,r,d,k)==(8,1,0,1))) for m in scales for r in (1,2,5) for d in range(4) for k in (0,1))
jobs.extend((m,r,d,k,14,0) for m in (8,64) for r in (1,5) for d,k in ((0,1),(3,0)))
def evaluate(tasks):
    inp=''.join(' '.join(map(str,x))+'\n' for x in tasks)
    return subprocess.check_output([exe],input=inp,text=True).splitlines()
with tempfile.TemporaryDirectory() as tmp:
    exe=tmp+'/run'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(root/'solve.cpp'),'-o',exe],check=True)
    with ThreadPoolExecutor(3) as pool:lines=sum(pool.map(evaluate,[jobs[j::3] for j in range(3)]),[])
tensor={};packets=[]
for line in lines:
    tag,mi,ri,*row=line.split()
    m=int(mi);r=int(ri);v=list(map(float,row))
    if tag=='T':
        w,c=v[:2];data=[v[j:j+6] for j in (2,8,14)]
        def rich(i):return [(4*a-b)/3 for a,b in zip(data[i+1],data[i])]
        f=rich(1)
        tensor[m,r]=dict(m=m,r=r,omega0=w,c=c,trials=data,metric=f,
            inverse_mass=[x*c*c/w for x in f],mass=[w/(c*c*x) for x in f[:3]],
            diff=max(abs(x-y) for x,y in zip(f,rich(0))))
    else:
        keys='axis kind count p speed side spread max_step residual max_qx direct check_error max_amp transfer_error'.split()
        packets.append(dict(m=m,r=r,**dict(zip(keys,v))))
def select(m,r=None,k=None):
    return [p for p in packets if p['m']==m and (p['r']==r or r is None) and (p['kind']==k or k is None) and p['count']==11]
for p in packets:
    a=tensor[p['m'],p['r']]
    p['continuum']=p['p']/math.hypot(p['p'],a['omega0']/a['c'])
    assert p['max_step']<20 and p['residual']<1.e-11 and p['check_error']<1.e-10
    assert p['max_qx']<math.pi/25
    if p['count']==14:
        old=next(o for o in select(p['m'],p['r'],p['kind']) if o['axis']==p['axis'])
        p['cutoff_change']=p['speed']-old['speed']
for m in scales:
    ts=[t for t in tensor.values() if t['m']==m]
    dev=max(abs(x-1) for z in ts for x in z['metric'][:3])
    if m==64:assert dev<.001
    print(m,'tensor',dev,'mixed',max(abs(x) for z in ts for x in z['metric'][3:]),'diff',max(z['diff'] for z in ts))
    for r in (1,2,5):
        print(m,r,'mass',*[round(x,6) for x in tensor[m,r]['mass']],*[tuple(round(p['speed'],7) for p in sorted(select(m,r,k),key=lambda a:a['axis'])) for k in (0,1)])
for name in ['spread','side','max_step','cutoff_change','check_error','max_qx','max_amp','transfer_error']:
    print(name,max(abs(x.get(name,0)) for x in packets))
print('minimum speed',min(p['speed'] for p in select(64,None,1)))
assert min(p['speed'] for p in select(64,None,1))>.98
assert len(tensor)==48 and len(packets)==104
(root/'results.json').write_text(json.dumps(dict(tensor=list(tensor.values()),packets=packets),indent=1)+'\n')
