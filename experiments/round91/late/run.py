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
out=[]
for n in map(int,sys.argv[1:] or (400,600)):
 data=array('d')
 with open(f'{n}.bin','rb') as f:
  data.fromfile(f,108*48*488)
  assert not f.read()
 if sys.byteorder!='little':data.byteswap()
 flags=[list(map(int,l.split()[1:])) for l in Path(f'{n}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(flags)==108
 for i,p in enumerate((0,-1000,1000)):
  for t in (20,40):
   rows=[]
   for a in range(-1,5):
    for b in range(-1,5):
     case=36*i+6*(a+1)+b+1
     assert flags[case]==[p,a,b,0]
     start=488*(48*case+t+1)
     z=sum(complex(data[k],data[k+1])**2 for k in range(start+366,start+488,2))/61
     amp=sqrt(abs(z));pred=3*round(phase(z)*5/tau)%5 if amp>1e-9 else None
     vals=[fmean(data[start+k-488*j] for j in range(8)) for k in range(366)]
     bands=[err(vals,low) for low in (8,16)]
     ok=pred==a*b%5 if min(a,b)>=0 else pred is None
     good=max(v['rms'] for v in bands)<.02
     rows.append(dict(a=a,b=b,pred=pred,amp=amp,ok=ok,good=good,bands=bands))
   main=[r for r in rows if min(r['a'],r['b'])>=0]
   ctr=[r for r in rows if min(r['a'],r['b'])<0]
   def summarize(q):
    return (sum(v['ok'] for v in q),sum(v['good'] for v in q),sum(v['ok'] and v['good'] for v in q),max(s['rms'] for v in q for s in v['bands']))
   print(n,p,t,summarize(main),min(v['amp'] for v in main),summarize(ctr),[max(s['rays'][k] for v in main for s in v['bands']) for k in range(3)],summarize([v for v in ctr if v['a']==-1]),summarize([v for v in ctr if v['b']==-1]))
   out.append(dict(n=n,ppm=p,t=t,main=summarize(main),control=summarize(ctr),rows=rows))
Path('results.json').write_text(json.dumps(out,indent=1))
