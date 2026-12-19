"""Rebuild reduced detector replays from direct nonlinear field archives."""
from scorepanel import *
import shutil,gzip,subprocess
from data import *
def subset(h,tile,i,stationary):
    d=isolate(h,tile,i,stationary)
    start=estimate('complex',h,*d[294][:2])
    r=round(4.5/h)
    def take(a,k,n):return [[a[j].real,a[j].imag]for j in range(k,k+n)]
    out=dict(U=take(d[294][0],-r,2*r+1),D=take(d[294][1],-r,2*r+1),r=r,samples={},weights={})
    if 'fail'in start:return out
    t0,t1=(270,421)if stationary else (294,394)
    for t in range(t0,t1):
        x=start['x']+(0 if stationary else start['v']*(t-294)*.1)
        if abs(x)>4:break
        j=floor(x/h)
        if t!=294:
            if stationary:out['samples'][t]=[j-2,take(d[t][0],j-2,6),take(d[t][1],j-2,6)]
            else:out['samples'][t]=[j,take(d[t][0],j,2),[]]
        if 294<=t<=393:
            idx=(1 if x>=0 else -1)*floor(abs(x)/h+.5)
            out['weights'][t]=[idx,*fractions(tile,h,t,x)]
    return out
def part(p,a,b):
    s=Path(p).read_text()
    return s[s.index(a):s.index(b)]
def source():
    return '''import gzip,hashlib,json
from pathlib import Path
from math import *
from cmath import phase
from bisect import bisect_left
'''+part('../design.py','K0=','def config')+part('../local/inspect_local.py','def linear','def extract')+part('../local/register.py','def raw_pair','def scan')+part('data.py','def library_at','def origin_weights')+part('analyze.py','def reference','def external')+part('analyze.py','def test_channel','def phase_control')
def archive(f,raw,src,protocol):
    f.mkdir(exist_ok=True)
    (f/'samples.gz').write_bytes(gzip.compress(json.dumps(raw,separators=(',',':'),allow_nan=False).encode(),compresslevel=3,mtime=0))
    (f/'verify.py').write_text(src)
    for p in ('gauge.py','protocol.md','withheld.md'):shutil.copy(p,f/p)
    shutil.copy(protocol,f/'volume.md')
    shutil.copy('../local/register.md',f/'register.md')
    (f/'replay.sh').write_text('#!/bin/sh\nset -eu\npython3 verify.py\npython3 gauge.py\n')
    files=sorted(p for p in f.iterdir()if p.name not in ('README.md','results.json','gauge.json','archive.sha256')and p.is_file())
    (f/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in files))
    subprocess.run(['sh','replay.sh'],cwd=f,check=True,stdout=subprocess.DEVNULL)
    return json.loads((f/'results.json').read_text())
def single(label):
    own=label=='blind'
    if own:
        folder=blind; group=cases(); name='results';f=folder/'portable';protocol=folder/'withheld.md'
    else:
        folder=base;group=next(r for (d,L),r in groupings().items()if f'd{d}L{L}'==label)
        name=label;f=folder/('portable'+name);protocol=folder/'protocol.md'
    full=json.loads((folder/(name+'.json')).read_text())['records']
    h=next(iter(group.values()))['h']
    raw=dict(h=h,targets={p:x[1]%5 for p,x in zip(poses,offsets)},external=analyze.external(),records={})
    for n,c in group.items():
        still=not c['velocity']
        if not still and n not in full:continue
        tiles=decode_file(folder/(n+'.bin'),h)
        raw['records']['stationary'if still else n]={p:[subset(h,z,i,still)for i in range(8)]for p,z in zip(poses,tiles)if own or p in ('origin','y','far')}
    replay=archive(f,raw,source()+(prior/'offline.inc').read_text(),protocol)
    assert replay.keys()==full.keys()
    for n,v in replay.items():
        for p,case in v.items():
            original=full[n][p]
            assert case['selected']==original['selected']
            for key,tables in case['tests'].items():
                for cal,result in tables.items():
                    assert result==original['scores']['blind' if key=='bank' else key][cal],(n,p,key,cal)
    print(label,len(replay),sum(map(len,replay.values())),(f/'samples.gz').stat().st_size)
    (f/'README.md').write_text('''# Reduced measurement replay

Run `sh replay.sh` in this directory with Python 3 and the standard library. The compressed input stores the pilot for every receiver channel and the later samples needed by the frozen interpolator. It includes precomputed concentration observations and withheld reference curves. The code recalculates the pilot choice, time and speed estimates, phase timing and timing-plus-concentration verdict. It checks that every concentration lookup lands at the archived index. See protocol.md for the detector and register.md for the age estimator. The independent gauge test uses synthetic fields. This package omits the field evolution and other detector paths.

Geometry '''+label+''' with spacing '''+str(h)+'''. Poses retained are '''+', '.join(next(iter(replay.values())))+'''. The nominal phase and velocity do not enter the pilot selection. File names carry preparation labels for comparisons after scoring.
''')
if __name__=='__main__':
    for label in sys.argv[1:]:single(label)
