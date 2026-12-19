import run,json,sys
from math import pi,tan
from cmath import exp
from array import array
from pathlib import Path
axes=[exp(-2j*pi*i/5) for i in range(5)]
slack=tan(pi/20)
def choose(signal):
 for i,c in enumerate(axes):
  v=c*signal
  if abs(v.real)>4e-8 and abs(v.imag)<slack*abs(v.real):return i
 return None
def receive(record,single):
 prev=None
 for t in range(7,81):
  offset=t*488+366
  if single:v=complex(record[offset+40],record[offset+41])
  else:v=sum(complex(record[k],record[k+1]) for k in range(offset,offset+122,2))/61
  curr=choose(v)
  if curr is not None and curr==prev:return t,curr
  prev=curr
 return None,None
def study(n):
 flags=[list(map(int,l.split()[1:])) for l in Path(f'{n}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(flags)==288
 rows=[]
 with open(f'{n}.bin','rb') as f:
  for i in range(288):
   d=array('d');d.fromfile(f,81*488)
   if sys.byteorder!='little':d.byteswap()
   for single in (False,True):
    t,pred=receive(d,single)
    e=run.errors(d,t)
    off,a,b,start,flag=flags[i]
    assert flag==0
    lag=t-start-1 if t is not None else None
    active=min(a,b)>=0
    ok=pred==a*b%5 and 1<=lag<=48 if active else pred is None
    joint=ok and (e is None or max(e)<.02)
    rows.append(dict(n=n,single=single,a=a,b=b,start=start,lag=lag,active=active,pred=pred,correct=ok,peak=max(e) if e else None,joint=joint))
  assert not f.read()
 for s in (False,True):
  pairs=[r for r in rows if r['active'] and r['single']==s]
  ctrl=[r for r in rows if not r['active'] and r['single']==s]
  print(n,'one' if s else 'all',sum(r['correct'] for r in pairs),sum(r['joint'] for r in pairs),sum(not r['joint'] for r in ctrl),max((r['peak'] for r in pairs if r['peak'] is not None),default=None))
 return rows
if __name__=='__main__':
 out=[]
 for n in map(int,sys.argv[1:] or (400,500,600)):out.extend(study(n))
 Path('linear.json').write_text(json.dumps(out,indent=1))
