from array import array
from math import pi,sqrt,fsum,isfinite
from pathlib import Path
import json,sys
def data(path):
 d=array('d')
 with path.open('rb') as f:
  d.fromfile(f,24576*18*3)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 return d
def stats(d,i,ray):
 offset=i*24576*18+ray*6
 e=[]
 for j in range(offset,offset+24576*18,144):
  errs=[]
  for k,r in enumerate((8,10,12)):
   x=fsum(d[q]-d[q+1] for q in range(j+2*k,j+144,18))*(4*pi*1.01*r*r/(8*.4))
   errs.append((x-1)**2)
  assert all(isfinite(x) for x in errs)
  e.append(sqrt(fsum(errs)/3))
 return dict(full=max(e),start=max(e[192:256]),final=max(e[-1024:]),per2048=[max(e[j:j+256]) for j in range(0,len(e),256)])
out=[]
ref=json.loads(Path('../../round80/projection/compare.json').read_text())
for n in map(int,sys.argv[1:] or (400,600)):
 d=data(Path(f'{n}.bin'))
 for i,p in enumerate((-1000,0,1000)):
  original=next(r['original'] for r in ref if r['N']==n and r['ppm']==p)
  rays=[stats(d,i,ray) for ray in range(3)]
  ratio=rays[0]['final']/original
  passed=(ratio<=.7 and rays[0]['final']<.03) if p else None
  print(n,p,'final',[round(x['final']*100,4) for x in rays],'full',[round(x['full']*100,4) for x in rays],ratio,passed)
  out.append(dict(N=n,ppm=p,original=original,rays=rays,ratio=ratio,passed=passed))
Path('results.json').write_text(json.dumps(out,indent=1))
