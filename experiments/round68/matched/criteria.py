import json
from pathlib import Path
from itertools import islice
def ratios(lines):
 data={}
 for l in lines:
  v,u,N,m,t,a,b,o,c,x,y,T,L,F,G=map(float,l.split())
  if v and m<2 and 240<=t<=300:data.setdefault((v,m,a,b),[]).append((L,L/T,L/max(2*F,2*G),abs(c-o)))
 out={}
 for (v,m,a,b),r in data.items():
  if m:continue
  blank=data[v,1,a,b]
  assert len(r)==len(blank)==61
  out.setdefault(str(v),[]).append(dict(a=a,b=b,share=min(h[1] for h in r),separation=min(h[3] for h in r),contrast=min(h[2] for h in r),blank=min(h[0]/z[0] for h,z in zip(r,blank))))
 for v,rows in out.items():
  print(v,len(rows),sum(r['share']>.5 and r['separation']>10 and r['contrast']>1 for r in rows),sum(r['blank']>1 for r in rows),min(r['share'] for r in rows),max(r['blank'] for r in rows))
 return out
if __name__=='__main__':
 with open('samples.txt') as f:Path('criteria.json').write_text(json.dumps(ratios(f),indent=1))
