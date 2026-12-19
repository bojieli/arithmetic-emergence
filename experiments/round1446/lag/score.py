from pathlib import Path
from itertools import accumulate
import base64,json,struct,csv,math
root=Path('../../round1445/signed')
refs={(float(r['h']),float(r['dt']),int(r['pct']),float(r['eps'])):r for r in csv.DictReader(open(root/'summary.csv')) if r['stop']=='15000'}
groups={}
for f in (root/'results').glob('*/*/*.out'):
 _,h,d,_,code,_=map(float,f.stem.split('_'))
 if f.parts[-3]=='1364' and 80<code<100:continue
 arm=('base' if code==100 else 'both') if f.parts[-3]=='1364' else ('central' if code<100 else 'ordinary')
 q=list(zip(*struct.iter_unpack('<dd',base64.b64decode(json.loads(f.read_text()),validate=True))))
 for b in ([50,60,70,80] if arm=='base' else [int(code)%100]):
  g=groups.setdefault((h,d,b),{})
  assert arm not in g
  g[arm]=q
rows=[];errors=[]
for key,g in sorted(groups.items()):
 if len(g)!=4 or any((*key,e) not in refs for e in (0,.006)):continue
 curves=[]
 for i,e in enumerate((0,.006)):
  a,o,c,z=[g[k][i] for k in ('base','ordinary','central','both')]
  y=[w-x-u+v for w,x,u,v in zip(z,o,c,a)]
  y=[v-y[0] for v in y]
  s=list(accumulate(y))
  def mean(j,n):return (s[j]-s[j-n]+.5*(y[j-n]-y[j]))/n
  errors.append(abs(mean(30000,2400)-float(refs[(*key,e)]['mean'])))
  curves.append([mean(j,240) for j in range(240,30001)])
 u,p=curves
 for level in (.005,.01,.02):
  i,j=[next((k for k,v in enumerate(x) if abs(v)>=level),None) for x in curves]
  r=dict(h=key[0],dt=key[1],pct=key[2],level=level,zero=None if i is None else 120+i/2,probe=None if j is None else 120+j/2,lag=None,raw=None,shifted=None,relative=None,passed=False)
  if i is not None and j is not None and max(i,j)+2800<len(u):
   def error(index):return [u[index+k]-p[j+k] for k in range(400,2801)]
   def rms(x):return math.sqrt(sum(t*t for t in x)/len(x))
   raw=rms(error(j))
   shifted=rms(error(i))
   relative=max(map(abs,error(i)))/max(map(abs,p[j+400:j+2801]))
   r.update(lag=(j-i)/2,raw=raw,shifted=shifted,relative=relative,passed=shifted<raw/2 and relative<.25)
  rows.append(r)
assert max(errors,default=0)<1e-10
print(len(errors),'of 24 histories',max(errors,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:
  if r['pct']==80 or r['level']==.01:print(*r.values())
