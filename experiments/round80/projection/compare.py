from array import array
from math import pi,sqrt,fsum,isfinite
from pathlib import Path
import json,sys
def data(path):
 d=array('d')
 with path.open('rb') as f:
  d.fromfile(f,24576*6*3)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 return d
def worst(d,i):
 offset=i*24576*6
 peak=0
 for j in range(offset+16384*6,offset+24576*6,48):
  errs=[]
  for k,r in enumerate((8,10,12)):
   x=fsum(d[q]-d[q+1] for q in range(j+2*k,j+48,6))*(4*pi*1.01*r*r/(8*.4))
   errs.append((x-1)**2)
  assert all(isfinite(x) for x in errs)
  peak=max(peak,sqrt(fsum(errs)/3))
 return peak
out=[]
for n in (400,600):
 baseline=data(Path('../longdetune')/f'{n}.bin')
 control=data(Path(f'{n}.bin'))
 for i,p in enumerate((-1000,0,1000)):
  original=worst(baseline,i)
  projected=worst(control,i)
  ratio=projected/original
  passed=(ratio<=.7 and projected<.03) if p else abs(projected-original)<.001
  print(n,p,original,projected,ratio,passed)
  out.append(dict(N=n,ppm=p,original=original,projected=projected,ratio=ratio,passed=passed))
Path('compare.json').write_text(json.dumps(out,indent=1))
