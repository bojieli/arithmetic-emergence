from array import array
from math import sqrt,pi,tau
from statistics import fmean
from cmath import phase
from pathlib import Path
import json,sys
def err(f,low):
 e=[];rays=[]
 for j in (1,2,3):
  h=.2*sqrt(j)
  ray=[]
  for i in range(1,121):
   r=h*i
   if low-1e-9<=r<=1.5*low+1e-9:
    k=(j-1)*122+i
    x=(f[k-1]-f[k+1])*4*pi*1.01*r*r/(2*h)-1
    ray.append(x*x)
  e+=ray
  rays.append(sqrt(fmean(ray)))
 return dict(rms=sqrt(fmean(e)),rays=rays)
from bound import bounds,score
bits=(16,18,20,21,22,23,24,25,26,28,30)
out=[]
bound=[]
for n in map(int,sys.argv[1:] or (400,500,600)):
 data=array('d')
 with open(f'{n}.bin','rb') as f:
  data.fromfile(f,108*45*488)
  assert not f.read()
 if sys.byteorder!='little':data.byteswap()
 flags=[list(map(int,l.split()[1:])) for l in Path(f'{n}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(flags)==108
 for method in range(45):
  bit=bits[method//4] if method<44 else None
  phase_offset=(method%4)*.25
  for i,p in enumerate((0,-1000,1000)):
   rows=[]
   for a in range(-1,5):
    for b in range(-1,5):
     case=36*i+6*(a+1)+b+1
     assert flags[case]==[p,a,b,0]
     start=488*(45*case+method)
     ar=[complex(data[k],data[k+1]) for k in range(start+366,start+488,2)]
     z=sum(v*v for v in ar)/61
     amp=sqrt(abs(z));pred=3*round(phase(z)*5/tau)%5 if amp>2.5e-7 else None
     vals=data[start:start+366]
     if bit is None:bound.append((min(a,b)>=0,*bounds(ar,vals,a,b)))
     bands=[err(vals,low) for low in (8,16)]
     ok=pred==a*b%5 if min(a,b)>=0 else pred is None
     worst=max(v['rms'] for v in bands)
     rows.append(dict(a=a,b=b,pred=pred,amp=amp,ok=ok,good=worst<.02,worst=worst))
   main=[r for r in rows if min(r['a'],r['b'])>=0]
   ctr=[r for r in rows if min(r['a'],r['b'])<0]
   out.append(dict(n=n,ppm=p,bits=bit,phase=phase_offset,hits=sum(r['ok'] for r in main),
      gradients=sum(r['good'] for r in main),joint=sum(r['good'] and r['ok'] for r in main),
      abstain=sum(r['pred'] is None for r in main),false=sum(not r['ok'] for r in ctr),
      worst=max(r['worst'] for r in main)))
for b in (*bits,None):
 group=[v for v in out if v['bits']==b]
 totals=lambda k:[sum(v[k] for v in group if v['phase']==p) for p in ((0,.25,.5,.75) if b else (0,))]
 print(b,'hits',totals('hits'),'false',totals('false'),'gradient',totals('gradients'),'worst',max(v['worst'] for v in group))
print('bounds',score(bound))
Path('results.json').write_text(json.dumps(dict(bound=score(bound),cases=out),indent=1))
