from pathlib import Path
from collections import deque
from math import cos,pi,tan
from cmath import exp
from array import array
from statistics import fmean
import json,sys
TWO=2*pi
axes=[exp(-1j*TWO*i/5) for i in range(5)]
gate=tan(pi/20)
def paths(targets):
 targets=set(targets)
 start=(0,0,0)
 todo=deque([start]);dist={start:0}
 while targets:
  x,y,z=todo.popleft()
  targets.discard((x,y,z))
  u=dist[x,y,z]+1
  for r in (-1,1,-5,5):
   for a in ((x+r,y,z),(x,y+r,(z+x*r)%5)):
    if a not in dist:
     dist[a]=u
     todo.append(a)
 return dist
def filters():
 full=list(range(-5,5));compact=list(range(-2,3));even=[2*x for x in compact]
 res={}
 for tag,xy in (('full',full),('close',compact),('even',even)):
  for labels in ((5,) if tag=='full' else (5,3,1)):
   if labels==5:weights={z:cos(TWO*z/5)/5 for z in range(5)}
   if labels==3:
    t=1/(2*(1-cos(TWO/5)))
    weights={0:t,1:-.5*t,4:-.5*t}
   if labels==1:weights={0:.5}
   mask=[];nodes=[]
   for j in xy:
    for x in xy:
     for z,w in weights.items():
      nodes.append((x,5*j,z))
      mask.append((50*(j+5)+5*(x+5)+z,w*exp(-1j*TWO*j/5)/(len(xy)**2*4194304)))
   dist=paths(nodes)
   radius=max(dist[n] for n in nodes)
   res[tag+str(labels)]=(mask,radius)
 return res
def decode(d,mask):
 prev=None
 for t in range(7,81):
  off=t*500
  val=sum(d[off+i]*w for i,w in mask)
  cand=None
  for j,a in enumerate(axes):
   z=a*val
   if abs(z.real)>4e-8 and abs(z.imag)<gate*abs(z.real):
    cand=j;break
  if cand is not None and cand==prev:return t,cand
  prev=cand
 return None,None
def error(record,t):
 v=[fmean(record[(t-j)*488+k] for j in range(8)) for k in range(366)]
 bands=[]
 for low in (8,16):
  e=[]
  for j in (1,2,3):
   h=.2*j**.5
   for i in range(1,121):
    r=h*i
    if low-1e-9<=r<=1.5*low+1e-9:
     k=(j-1)*122+i
     e.append(((v[k-1]-v[k+1])*4*pi*1.01*r*r/(2*h)-1)**2)
  bands.append(fmean(e)**.5)
 return max(bands)
def study(n):
 flags=[list(map(int,l.split()[1:])) for l in Path(f'{n}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(flags)==288
 settings=filters()
 rows=[]
 with open(f'{n}.bin','rb') as f, open(Path('../../round95/unscheduled')/f'{n}.bin','rb') as g:
  for i in range(288):
   d=array('i');d.fromfile(f,81*500)
   data=array('d');data.fromfile(g,81*488)
   if sys.byteorder!='little':d.byteswap();data.byteswap()
   detected={key:decode(d,mask) for key,(mask,_) in settings.items()}
   offset,a,b,start,flag=flags[i]
   assert flag==0
   errors={t:error(data,t) for t in set(t for t,j in detected.values()) if t is not None}
   for key,(t,label) in detected.items():
    active=min(a,b)>=0
    lag=t-start-1 if t is not None else None
    ok=label==a*b%5 and 1<=lag<=48 if active else label is None
    peak=errors.get(t)
    joint=ok and (peak is None or peak<.02)
    rows.append(dict(n=n,a=a,b=b,start=start,method=key,active=active,lag=lag,label=label,ok=ok,peak=peak,joint=joint))
  assert not f.read() and not g.read()
 totals=[]
 for key,(mask,r) in settings.items():
  pairs=[v for v in rows if v['active'] and v['method']==key]
  ctr=[v for v in rows if not v['active'] and v['method']==key]
  delays=[v['lag'] for v in pairs if v['ok']]
  record=dict(method=key,n=n,sites=len(mask),radius=r,hits=sum(v['ok'] for v in pairs),joint=sum(v['joint'] for v in pairs),false=sum(not v['ok'] for v in ctr),silence=sum(v['label'] is None for v in pairs),lag=[min(delays,default=None),max(delays,default=None)])
  print(record)
  totals.append(record)
 return totals,rows
if __name__=='__main__':
 summary=[];records=[]
 for n in map(int,sys.argv[1:] or (400,500,600)):
  s,r=study(n);summary+=s;records+=r
 Path('results.json').write_text(json.dumps(dict(summary=summary,readings=records),indent=1))
