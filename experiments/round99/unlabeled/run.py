from math import pi,tan
from array import array
from pathlib import Path
from cmath import exp
import sys,json
axes=[exp(-2j*pi*i/5) for i in range(5)]
slack=tan(pi/20)
def choose(v):
 for j,w in enumerate(axes):
  z=v*w
  if abs(z.real)>4e-8 and abs(z.imag)<slack*abs(z.real):return j
 return None
def receive(d):
 prev=[None]*4
 ans=[None]*4
 for t in range(7,81):
  z=[0j]*4
  for j in range(10):
   r=[0.]*4
   for x in range(10):
    k=t*500+50*j+5*x
    v=d[k:k+5]
    span=max(v)-min(v)
    mean=sum(v)/5
    dev=sum(abs(u-mean) for u in v)/5
    r[0]+=span;r[2]+=dev
    if x%2 and j%2:r[1]+=4*span;r[3]+=4*dev
   for m in range(4):z[m]+=axes[j%5]*r[m]/(4194304*100)
  for m in range(4):
   label=choose(z[m])
   if ans[m] is None and label is not None and label==prev[m]:ans[m]=(t,label)
   prev[m]=label
  if all(ans):break
 return ans
def study(n):
 base=Path('../../round96/aperture')
 flags=[list(map(int,l.split()[1:])) for l in (base/f'{n}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(flags)==288
 rows=[]
 with (base/f'{n}.bin').open('rb') as f:
  for i in range(288):
   d=array('i');d.fromfile(f,81*500)
   if sys.byteorder!='little':d.byteswap()
   ans=receive(d)
   off,a,b,start,flag=flags[i];assert flag==0
   for method,event in zip(('range','range_even','deviation','deviation_even'),ans):
    t,j=event if event is not None else (None,None)
    lag=t-start-1 if t is not None else None
    active=min(a,b)>=0
    ok=j==a*b%5 and 1<=lag<=48 if active else j is None
    rows.append(dict(n=n,a=a,b=b,start=start,method=method,active=active,lag=lag,label=j,ok=ok))
  assert not f.read()
 for method in ('range','range_even','deviation','deviation_even'):
  pairs=[v for v in rows if v['active'] and v['method']==method]
  ctrl=[v for v in rows if not v['active'] and v['method']==method]
  delays=[v['lag'] for v in pairs if v['ok']]
  print(n,method,'correct silent wrong false',sum(v['ok'] for v in pairs),sum(v['label'] is None for v in pairs),sum(v['label'] is not None and not v['ok'] for v in pairs),sum(not v['ok'] for v in ctrl),'delay',min(delays,default=None),max(delays,default=None))
 return rows
if __name__=='__main__':
 rows=[]
 for n in map(int,sys.argv[1:] or (400,500,600)):rows+=study(n)
 Path('results.json').write_text(json.dumps(rows,indent=1))
