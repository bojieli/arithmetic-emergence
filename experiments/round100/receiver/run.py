from pathlib import Path
from array import array
from math import tan,pi
from cmath import exp
import sys,json
axes=[exp(-2j*pi*j/5) for j in range(5)]
gate=tan(pi/20)
def schedule(even):
 xy=list(range(-4,5,2)) if even else list(range(-5,5))
 R=max(map(abs,xy))
 B=22+R
 seen=set();packets=0
 def send(s,a,b):
  nonlocal packets
  key=(s,a,b)
  assert key not in seen
  seen.add(key)
  packets+=1
 def walk(p,step):
  x,y,z=p
  if step==0:return (x+1,y,z)
  if step==1:return (x,y+1,(z+x)%5)
  if step==2:return (x-1,y,z)
  return (x,y-1,(z-x)%5)
 deadlines=[]
 for f in range(81):
  block,i=divmod(f,4)
  base=1+B*block
  if i==0:
   seen={a for a in seen if a[0]>=base}
  assert base+i>=f+1
  local={}
  for j in xy:
   for x in xy:
    route=[]
    for z in range(5):
     p=(x,5*j,z)
     if z==0:route.append(z)
     for t in range(16):
      nxt=walk(p,t%4)
      send(base+i+t,p,nxt)
      p=nxt
      if t%4==3:
       assert p==(x,j*5,(z+1+t//4)%5)
       if p[2]==0:route.append(z)
    assert sorted(route)==list(range(5))
    local[x,j]=route
  sx=base+19+i
  assert sx>=base+i+16
  rows={}
  for j in xy:
   row=[(0,j)]
   for direction in (-1,1):
    ready=sx
    for k in range(R,0,-1):
     x=direction*k
     if x in xy:row.append((x,j))
     if not any(abs(u)>=k and u*direction>0 for u in xy):continue
     t=sx+R-k
     assert ready<=t
     send(t,(x,5*j,0),(x-direction,5*j,0))
     ready=t+1
    assert ready<=sx+R
   assert sorted(row)==[(x,j) for x in xy]
   rows[j]=[[50*(j+5)+5*(x+5)+z for z in local[x,j]] for x,j in row]
  sy=base+19+R+i*R
  assert sx+R<=sy
  for j in xy:
   direction=1 if j>0 else -1
   k=j
   t=sy
   while k:
    send(t,(0,k*5,0),(0,(k-direction)*5,0))
    k-=direction
    t+=1
   assert t<=sy+R
  deadlines.append(sy+R)
 assert deadlines[-1]==(548 if even else 570)
 assert all(b>a for a,b in zip(deadlines,deadlines[1:]))
 return rows,deadlines,packets
def read(rows,deadlines,even,d):
 prev=None;peak=0;decision=None
 for f in range(81):
  z=0j
  for j,group in rows.items():
   total=0
   for indices in group:
    vals=[d[f*500+k] for k in indices]
    assert min(vals)>=-2**29 and max(vals)<2**29
    if even:
     s=sum(vals)
     total+=sum(abs(5*x-s) for x in vals)
    else:total+=max(vals)-min(vals)
   peak=max(peak,total)
   assert total<2**39
   z+=total*axes[j%5]
  z/=2**22*len(rows)**2*(25 if even else 1)
  if f<7 or decision is not None:continue
  curr=None
  for k,v in enumerate(axes):
   p=v*z
   if abs(p.real)>4e-8 and abs(p.imag)<gate*abs(p.real):curr=k;break
  if curr is not None and curr==prev:decision=(curr,f+1,deadlines[f])
  prev=curr
 return decision,peak
def study(n,even,ref,spec):
 rows,D,count=spec
 source=Path('../../round96/aperture')
 flags=[list(map(int,l.split()[1:])) for l in (source/f'{n}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(flags)==288
 results=[];peak=0
 with open(source/f'{n}.bin','rb') as f:
  for i,(_,a,b,s,flag) in enumerate(flags):
   d=array('i');d.fromfile(f,81*500)
   if sys.byteorder!='little':d.byteswap()
   decision,high=read(rows,D,even,d)
   peak=max(peak,high)
   code,t,ready=decision if decision is not None else (None,None,None)
   item=ref[n,a,b,s,('deviation_even' if even else 'range')]
   lag=t-s-2 if t is not None else None
   latency=ready-s-2 if ready is not None else None
   assert code==item['label'] and lag==item['lag']
   results.append(dict(a=a,b=b,delay=s,code=code,lag=lag,central=latency,ok=item['ok']))
  assert not f.read()
 lags=[r['central'] for r in results if r['central'] is not None]
 print(n,even,'correct',sum(r['ok'] for r in results),'range',min(lags),max(lags),'finish',D[-1],'packets',count,'peak',peak,flush=True)
 return dict(n=n,even=even,packets=count,deadline=D[-1],peak=peak,records=results)
if __name__=='__main__':
 ref={(r['n'],r['a'],r['b'],r['start'],r['method']):r for r in json.loads(Path('../../round99/unlabeled/results.json').read_text())}
 out=[]
 for even in (False,True):
  spec=schedule(even)
  for n in map(int,sys.argv[1:] or (400,500,600)):out.append(study(n,even,ref,spec))
 Path('results.json').write_text(json.dumps(out,indent=1))
