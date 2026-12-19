import math,cmath,json,sys
from pathlib import Path
def decode(z):return 3*round(cmath.phase(z)*5/(2*math.pi))%5 if abs(z)>1e-24 else None
orig=Path('../../round59/volume/150.txt').read_text().splitlines()
partial='--partial' in sys.argv
raw=Path('samples.part' if partial else 'samples.txt').read_text().splitlines()
if not partial:assert len(raw)==900
out=[]
for i,l in enumerate(raw):
 v=l.split()
 if partial and (len(v)<160 or (len(v)-17)%3):continue
 m,blank,a,b,t=map(int,v[:5]);start,c=map(float,v[5:7]);vals=list(map(float,v[7:17]))
 assert len(v[17:])%3==0
 if i<450:assert max(abs(x-y) for x,y in zip(map(float,v[:17]),map(float,orig[i].split())))<1e-7
 halves=[0j,0j];lines=[]
 for j in range(17,len(v),3):
  w=int(v[j]);z=complex(*map(float,v[j+1:j+3]));lines.append(z)
  halves[int(math.remainder(w-c,2*m)>0)]+=z
 assert abs(sum(lines)-complex(*vals[-2:]))<1e-9
 z2=sum(z*z for z in lines)
 item=dict(separation=min(.2*abs(math.remainder(k*(c-start),2*m)) for k in (1,2)),speed=.35 if i<450 else .27,blank=blank,a=a,b=b,t=t/5,total=vals[0],local=vals[1],fixed=vals[2],mirror=vals[3],coherence=abs(z2)/sum(abs(z)**2 for z in lines))
 for key,q in [('original',sum(lines)**2),('strips',z2),('halves',sum(z*z for z in halves))]:item[key]=decode(q)==a*b%5
 out.append(item)
for v in (.35,.27):
 for blank in (0,1):
  rows=[r for r in out if r['speed']==v and r['blank']==blank]
  print(v,blank,len(rows),*[sum(r[key] for r in rows) for key in ('original','strips','halves')])
if not partial:
 for i,r in enumerate(out):
  if r['blank']:continue
  b=out[i+225]
  assert b['blank'] and all(b[n]==r[n] for n in ('speed','a','b','t'))
  r['eligible']=r['separation']>10
  r['spatial']=r['local']>max(.5*r['total'],2*r['fixed'],2*r['mirror'],b['local'])
 Path('results.json').write_text(json.dumps(out,indent=1))
