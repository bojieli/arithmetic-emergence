import math,json,sys
from array import array
from pathlib import Path
def weights(R):
 acc={}
 norm=0
 for y in range(31):
  for z in range(31):
   for j in range(1,31):
    d=j*j+y*y+z*z
    if d>900:break
    u=math.exp(-.02*d)*(2 if y else 1)*(2 if z else 1)
    acc[j,y,z]=u*.2*j
    norm+=2*u
   if y*y+z*z<=900:norm+=math.exp(-.02*(y*y+z*z))*(2 if y else 1)*(2 if z else 1)
 return [((z*31+y)*151+5*R,j,u/norm) for (j,y,z),u in acc.items()]
W={r:weights(r) for r in range(8,25,4)}
out=[]
for k in (0,1):
 c2=1+.04*[.25,.20890894205034952][k]
 with open(str(k)+'.bin','rb') as f:
  a={}
  for sign in [1,-1]:
   for amp in [1,-1,10,-10]:
    for mode in [0,1]:
     d=array('d');d.fromfile(f,151*31*31)
     if sys.byteorder!='little':d.byteswap()
     for R,w in W.items():
      val=math.fsum((d[i+j]-d[i-j])*u for i,j,u in w)
      a[sign,amp,mode,R]=val
  assert not f.read()
 for sign in [1,-1]:
  for amp in [1,10]:
   for R in W:
    values=[]
    for mode in [0,1]:
     p=a[sign,amp,mode,R];q=a[sign,-amp,mode,R]
     assert p==(-1 if not mode else 1)*a[-sign,-amp,mode,R]
     factor=-4*math.pi*c2*R*R/amp
     values.extend([factor*(p-q)/2,factor*(p+q)/2])
    out.append(dict(k=k,sign=sign,amp=amp,r=R,linear=values[0],linear_even=values[1],quadratic=values[2],quadratic_even=values[3]))
    if sign==1 and amp==1: print(k,R,*['%.7g'%x for x in values])
print('worst',max(abs(x['linear']-1) for x in out),max(abs(x['quadratic']) for x in out))
Path('results.json').write_text(json.dumps(out,indent=1))
