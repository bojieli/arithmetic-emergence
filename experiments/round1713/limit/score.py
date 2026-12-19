from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 print(f)
 for r in json.loads(f.read_text()):
  m=r['matched']
  if len(m)>1:
   v,a,b,i,j,k,l,p,q=m
   assert min(j-i,l-k)>=r['lag']
   assert abs(v-(q-p-.5*(j-i-l+k)-.02*(abs(p)+abs(q)))*2e6/(j-i+l-k))<1e-5
  print(r['site'],r['mode'],r['lag']//2,r['avg'],r['valid'],*[round(max(0,r[t][0]),3) for t in ['nested','smooth','matched']],m[1:7])
