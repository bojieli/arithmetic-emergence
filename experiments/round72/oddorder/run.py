from array import array
from math import sqrt,log2
from pathlib import Path
import json,sys
times=list(range(1,11))+list(range(20,601,10))
data={}
def read(f):
 x=array('d');x.fromfile(f,12000)
 if sys.byteorder!='little':x.byteswap()
 return x
with open('samples.bin','rb') as f:
 for n in range(6):
  plus=[read(f) for _ in range(2*len(times)*3)]
  i=0
  for m in [0,1]:
   for t in times:
    for a in range(3):
     x=plus[i];i+=1;y=read(f)
     even=odd=0.
     for u,v in zip(x,y):
      if u!=0. or v!=0.:
       even+=(u+v)**2
       odd+=(u-v)**2
     data.setdefault((m,a,t),[]).append([sqrt(even)/2,sqrt(odd)/2])
 assert not f.read()
out=[]
for (m,a,t),seq in data.items():
 ratios=[x/y for x,y in seq]
 out.append(dict(mode=m,a=a,t=t,norm=seq,ratio=ratios))
 if a==2 and t in [1,2,10,240,300,600]:print(m,a,t,*['%.3g'%x for x in ratios], 'last even %.3g'%seq[-1][0])
Path('results.json').write_text(json.dumps(out,indent=1))
