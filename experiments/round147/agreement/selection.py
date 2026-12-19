from pathlib import Path
import os,sys
here=Path.cwd();os.chdir('../../round143/delivery');sys.path.insert(0,'.')
from score import *
c0=c
rows=json.load(open(here/'../../round146/background/pairs.json'))
z={(j[6],j[2],j[3]):r for j,r in rows}
for g in [.001,.032]:
 for mult in [1,1024]:
  for shift in range(6):
   count=Counter()
   for j,r in rows:
    if j[6]!=g or min(j[2:4])<0:continue
    target=j[2]*j[3]%5
    out=[]
    for x,y in zip(r,z[0,j[2],j[3]]):
     w=(x if shift<5 else y).copy()
     for i in [11,16,21]:w[i]/=mult
     h=aperture(w,0)[1]
     mean=aperture(x,0)[2]
     c=(h+shift)%5 if h!=5 else 5
     out.append(c if c==mean else 5)
    i,v=first(out,3)
    count['confirmed']+=v==target
    count['fixed']+=out[294]==target
    count['fixed3']+=out[292:295]==[target]*3
    if i<0:continue
    end=next((n for n in range(i,len(r)) if all(c0*(r[n][0]-r[t][0])>=1.1+abs(r[n][4]-r[t][10]) for t in range(i-2,i+1))),None)
    if end is not None:count['enclosed']+=v==target and min(r[end][6:8])>=.5
   print(g,mult,shift,dict(count))
