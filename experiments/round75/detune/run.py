import math,json,sys
from array import array
from statistics import mean
from pathlib import Path
def rms(z):return math.sqrt(mean(x*x for x in z))
out=[]
m=401;L=480*3*m
for k in range(2):
 d=array('d')
 with open(str(k)+'.bin','rb') as f:
  d.fromfile(f,10*L)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 g=[float(l.split()[-1]) for l in Path(str(k)+'.log').read_text().splitlines() if l.startswith('mean ')]
 assert len(g)==120
 dt,A,K=[(.19671567867310397,84.7944954564049,.25),(.2,84.79318771573914,.20890894205034952)][k]
 for idx,gain in enumerate([.99,.999,1,1.001,1.01]):
  p=q=A*gain;carrier=[]
  for n in range(480):
   p,q=q,2*q-p+dt**2*q*(.2*math.log(abs(q))-1-12*(K+1))
   carrier.append(q)
  for end in (320,480):
   err=[];shape=[]
   for j in (1,2,3):
    h=.2*math.sqrt(j)
    def val(i):
     start=2*idx*L+(end-40)*m*3+(j-1)*m+i
     return mean((d[t]-d[t+L])/2 for t in range(start,start+120*m,3*m))
    for i in range(1,200):
     r=h*i
     if 8-1e-9<=r<=24+1e-9:
      scale=4*math.pi*(1+.04*K)*r
      err.append(r*(val(i-1)-val(i+1))/(2*h)*scale-1)
      shape.append(val(i)*scale-1)
   y=idx*24+end//40-1
   z=dict(k=k,gain=gain,end=end,field=rms(shape),gradient=rms(err),peak=max(map(abs,err)),zero=(g[y]-g[y+12])/2,drift=max(abs(x-carrier[i%8]) for i,x in enumerate(carrier[:end]))/A)
   out.append(z)
   print(*[round(x,6) for x in z.values()])
Path('results.json').write_text(json.dumps(out,indent=1))
