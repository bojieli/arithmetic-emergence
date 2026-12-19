from array import array
from math import pi,sqrt,fsum,isfinite
from pathlib import Path
import json,sys
def data(path,cols):
 d=array('d')
 with path.open('rb') as f:
  d.fromfile(f,24576*cols*(6 if cols==6 else 3))
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 return d
def stats(d,i,cols):
 offset=i*24576*cols
 e=[]
 for j in range(offset,offset+24576*cols,8*cols):
  errs=[]
  for k,r in enumerate((8,10,12)):
   x=fsum(d[q]-d[q+1] for q in range(j+2*k,j+8*cols,cols))*(4*pi*1.01*r*r/(8*.4))
   errs.append((x-1)**2)
  assert all(isfinite(x) for x in errs)
  e.append(sqrt(fsum(errs)/3))
 return dict(full=max(e),start=max(e[:256]),final=max(e[-1024:]),per2048=[max(e[j:j+256]) for j in range(0,len(e),256)])
out=[]
for n in map(int,sys.argv[1:] or (400,600)):
 d=data(Path(f'{n}.bin'),6)
 ref=data(Path('../antipodal')/f'{n}.bin',18)
 means={}
 for row in Path(f'{n}.log').read_text().splitlines():
  if row.startswith('mean '):
   _,w,p,r,t,x=row.split()
   means.setdefault((int(w),int(p),int(r)),[]).append((int(t),float(x)))
 for b,width in enumerate((160,168)):
  for i,p in enumerate((-1000,0,1000)):
   ramp={400:816,600:1224}[n]
   curve=means[(width,p,ramp)]
   assert [t for t,x in curve]==list(range(32,24577+ramp,32))
   assert all(isfinite(x) for t,x in curve)
   peak=max(abs(x) for t,x in curve)
   late=max(abs(x) for t,x in curve if t>ramp+16384)
   first=next((t for t,x in curve if abs(x)>.001),None)
   original=stats(ref,i,18)
   values=stats(d,b*3+i,6)
   start_diff=abs(values['start']-original['start'])
   late_diff=abs(values['final']-original['final'])
   passed=(start_diff<.0001 if p else late_diff<.0001) if not b else ((late>.001 and values['final']>.03) if p else (late<.001 and values['final']<.03))
   print(n,width,p,'means %.4g %.4g'%(peak,late),first,'early %.4g late %.4g diffs %.3g %.3g'%(values['start'],values['final'],start_diff,late_diff),passed)
   out.append(dict(N=n,width=width,ppm=p,mean=peak,mean_late=late,first=first,original=original,values=values,start_diff=start_diff,late_diff=late_diff,passed=passed))
Path('results.json').write_text(json.dumps(out,indent=1))
