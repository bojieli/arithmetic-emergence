from pathlib import Path
import sys,hashlib,gzip,shutil,json
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round306'/'clock'))
from shared import *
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
def bundle():
    raw=dict(h=.05,targets={p:x[1]%5 for p,x in zip(poses,offsets)},external=analyze.external(),records={})
    f=prior/'portable';f.mkdir(exist_ok=True)
    for n,c in z307.items():
        tiles=decode_file(prior/(n+'.bin'),c['h'])
        still=not c['velocity']
        raw['records']['stationary'if still else n]={p:[subset(.05,z,i,still)for i in range(8)]for p,z in zip(poses,tiles)}
    (f/'samples.gz').write_bytes(gzip.compress(json.dumps(raw,separators=(',',':')).encode(),compresslevel=3,mtime=0))
    src='''import gzip,hashlib,json
from pathlib import Path
from math import *
from cmath import phase
from bisect import bisect_left
'''
    src+=part('../design.py','K0=','def config')
    src+=part('../local/inspect_local.py','def linear','def extract')
    src+=part('../local/register.py','def raw_pair','def scan')
    src+=part('data.py','def library_at','def origin_weights')
    src+=part('analyze.py','def reference','def external')
    src+=part('analyze.py','def test_channel','def phase_control')
    src+=(prior/'offline.inc').read_text()
    (f/'verify.py').write_text(src)
    for p in ('gauge.py','protocol.md','withheld.md'):shutil.copy(p,f/p)
    shutil.copy(prior/'protocol.md',f/'volume.md')
    shutil.copy('../local/register.md',f/'register.md')
    (f/'replay.sh').write_text('#!/bin/sh\nset -eu\npython3 verify.py\npython3 gauge.py\n')
    files=sorted(p for p in f.iterdir()if p.name not in ('README.md','results.json','gauge.json','archive.sha256')and p.is_file())
    (f/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in files))
if __name__=='__main__':bundle()
