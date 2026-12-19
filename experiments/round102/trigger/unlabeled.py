from math import pi,tan,cos
from cmath import exp
from array import array
from statistics import fmean
from pathlib import Path
import sys,json
C=[cos(2*pi*i/5) for i in range(5)]
R=[exp(-2j*pi*i/5) for i in range(5)]
gate=tan(pi/20)
W=[C[i%5]*R[(i//50)%5]/500 for i in range(500)]
def decide(sequence,cut):
 prev=None
 for i,p in enumerate(sequence):
  cand=None
  for j,c in enumerate(R):
   u=p*c
   if abs(u.real)>cut and abs(u.imag)<gate*abs(u.real):cand=j;break
  if cand is not None and cand==prev:return i,cand
  prev=cand
 return None,None
def study(n,method):
 flags=[list(map(int,l.split()[1:])) for l in Path(f'{n}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(flags)==288
 out=[]
 with open(f'{n}.bin','rb') as f:
  for j,(offset,phase,center,a,b,flag) in enumerate(flags):
   assert flag==0 and offset=={400:0,500:1000,600:-1000}[n]
   assert (j//6)%6-1==a and j%6-1==b
   d=array('d');d.fromfile(f,502*34)
   if sys.byteorder!='little':d.byteswap()
   seq=[]
   for i in range(34):
    z=0j
    for pos in range(100):
     k=502*i+5*pos
     v=d[k:k+5]
     u=fmean(v)
     t=(max(v)-min(v)) if method=='range' else fmean(abs(x-u) for x in v)
     z+=t*R[(pos//10)%5]
    seq.append(z/100)
   active=min(a,b)>=0
   for cut in (1e-8,):
    i,code=decide(seq,cut)
    lag=i-9-phase if i is not None else None
    ok=code==a*b%5 and lag>=1 if active else code is None
    def err(t):
     return abs(4*pi*1.01*400*fmean(d[502*k+500]-d[502*k+501] for k in range(t-7,t+1))/.4-1)
    e=err(i) if center and i is not None and i>=7 else None
    out.append(dict(method=method,n=n,phase=phase,offset=offset,center=center,a=a,b=b,active=active,cut=cut,label=code,lag=lag,ok=ok,peak=max(map(abs,seq)),error=e,final=err(33) if center else None))
  assert not f.read()
 for center in (100,):
  for cut in (1e-8,):
   trials=[q for q in out if q['center']==center and q['cut']==cut]
   pairs=[q for q in trials if q['active']]
   ctrl=[q for q in trials if not q['active']]
   peak=max(v['peak'] for v in ctrl)
   print(method,n,center,cut,'max err,lag',max((v['error'] for v in pairs if v['error'] is not None),default=None),min((v['lag'] for v in pairs if v['ok']),default=None),max((v['lag'] for v in pairs if v['ok']),default=None),'pass,abstain,false,control peak',sum(v['ok'] for v in pairs),sum(v['label'] is None for v in pairs),sum(not v['ok'] for v in ctrl),peak,'both,gradient supported,final',sum(v['ok'] and v['error'] is not None and v['error']<.02 for v in pairs),sum(v['error'] is not None for v in pairs),sum(v['final'] is not None and v['final']<.02 for v in pairs))
 return out
if __name__=='__main__':
 out=[]
 for method in ("range","deviation"):
  for n in map(int,sys.argv[1:] or (400,500,600)):out+=study(n,method)
 Path('unlabeled.json').write_text(json.dumps(out,indent=1))
