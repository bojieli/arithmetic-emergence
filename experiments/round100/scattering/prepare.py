from pathlib import Path
import json
src=Path('../../round96/core')
s=(src/'original.cu').read_text().split('__global__ void collapse')[0]
s=s.replace('W=w>c.n/2?w-c.n:w;', 'W=(w+c.n-250)%c.n; if(W>c.n/2)W-=c.n;')
assert '250' in s
Path('matter.cu').write_text(s+Path('pair.inc').read_text())
s=(src/'launch.py').read_text().replace('[0,1,2,3]','[0,1,2,3,4,5,6,7]').replace("*c['cell']","*c['cell'],c['shift']")
Path('launch.py').write_text(s)
v=json.loads((src/'cases.json').read_text())
a=[]
for k,big,level in [(0,0,0),(2,0,0),(0,0,1),(2,0,1),(0,1,1),(2,1,1),(1,0,0),(1,0,1)]:
  x=v[level].copy()
  x.update(m=540 if big else 500,n=1440 if big else 1200,steps=2560,shift=k)
  del x['predicted']
  a.append(x)
Path('cases.json').write_text(json.dumps(a,indent=1)+'\n')
