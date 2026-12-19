import sys,math,cmath,json
from array import array
from pathlib import Path
sys.path.insert(0,'../lift')
from run import coeff,decoded,cases
data=array('d',Path('../lift/profiles.bin').read_bytes())
if sys.byteorder!='little':data.byteswap()
_,jobs=next(cases())
out={}
for time,index in [(.8,2),(1.6,3)]:
 for d in (1,2,4,8,16,32,64,128):
  samples=[]
  for i,(a,b,D,g,_,_) in enumerate(jobs):
   if D!=d:continue
   n=26*(5*i+index)+1
   samples.append(([v/d for v in data[n:n+25]],a*b%5 if min(a,b)>=0 and g else None))
  rows=[]
  for k in range(24,61):
   step=2**-k; ok=miss=false=0; safe=True
   for v,r in samples:
    x,y=[coeff(v,1,j) for j in (0,1)]
    z=[step*round(t/step) for t in v]
    guess=decoded(coeff(z,1,0),coeff(z,1,1),step)
    m=min(abs(x),abs(y))
    if r is None:
     false+=guess!=None
     safe &= m<=step/2
    else:
     ok+=r==guess;miss+=guess==None
     err=abs(math.remainder(cmath.phase(y*x.conjugate())-4*math.pi*r/5,math.pi))
     safe &= m>1.5*step and err+sum(math.asin(step/2/abs(w)) for w in (x,y))<math.pi/10
   if safe:assert ok==25 and not false
   rows.append([k,ok,miss,false,safe])
  good=1+max([23]+[k for k,o,m,f,s in rows if o<25 or f])
  print(time,d,good if good<=60 else None,min(k for k,o,m,f,s in rows if o==25 and not f),min(k for k,o,m,f,s in rows if s),rows[12][1:4])
  out[f'{time}/{d}']=rows
Path('results.json').write_text(json.dumps(out))
