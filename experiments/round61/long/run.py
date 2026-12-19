"""Analyze archived complete trials. Partial mode checks only completed data rows."""
import math,cmath,json,sys
from pathlib import Path
def decode(z):return 3*round(cmath.phase(z)*5/(2*math.pi))%5 if abs(z)>1e-24 else None
partial='--partial' in sys.argv
allout=[]
for amp in ('.01','.005'):
 file=Path('samples'+amp+'.txt')
 if not file.exists() and partial:
  file=Path(amp+'.part')
  if not file.exists():continue
 raw=file.read_text().splitlines()
 d={}
 for l in raw:
  v=l.split()
  if partial and (len(v)<160 or (len(v)-17)%3):continue
  m,blank,a,b,t=map(int,v[:5]);start,c=map(float,v[5:7]);tot,local,fixed,mirror,ps,pl,pf,pm,X,Y=map(float,v[7:17])
  assert m==200 and t in range(195,543,15)
  positions=list(map(int,v[17::3]))
  assert positions==[i for i in range(400) if abs(.2*math.remainder(i-c,400))<=5]
  waves=[complex(*map(float,v[j+1:j+3])) for j in range(17,len(v),3)]
  assert abs(sum(waves)-complex(X,Y))<1e-9
  sep=min(.2*abs(math.remainder(k*(c-start),400)) for k in (1,2))
  phase=sum(z*z for z in waves)
  row=dict(m=m,blank=blank,a=a,b=b,eligible=sep>10,sep=sep,t=t/5,total=tot,local=local,fixed=fixed,mirror=mirror,share=local/tot,coherence=abs(phase)/sum(abs(z)**2 for z in waves),strip=decode(phase)==a*b%5,original=decode(complex(X,Y)**2)==a*b%5)
  d[blank,a,b,t]=row
 if not partial:assert len(d)==1200
 print(amp,len(d))
 measured=[]
 for t in range(195,543,15):
  rows=[z for (blank,a,b,j),z in d.items() if not blank and j==t]
  if len(rows)!=25:continue
  if not all((1,r['a'],r['b'],t) in d for r in rows):
   if partial:print('no blank yet',t/5,sum(r['strip'] for r in rows),sum(r['share']>.5 for r in rows))
   continue
  for r in rows:
   ctrl=d[1,r['a'],r['b'],t]
   r['spatial']=r['local']>max(.5*r['total'],2*r['fixed'],2*r['mirror'],ctrl['local'])
   r['joint']=r['spatial'] and r['strip'] and r['eligible']
  stats=dict(t=t/5,eligible=all(z['eligible'] for z in rows),minimum=min(z['share'] for z in rows),nz=sum(z['joint'] and bool(z['a']*z['b']) for z in rows))
  for k in ('strip','original','spatial','joint'):stats[k]=sum(z[k] for z in rows)
  print(stats['t'],stats['eligible'],stats['strip'],stats['original'],stats['joint'],stats['nz'],round(stats['minimum'],3))
  measured.append(stats)
 allout.append(dict(amp=amp,measurements=measured,records=list(d.values())))
if not partial:Path('results.json').write_text(json.dumps(allout,indent=1))
