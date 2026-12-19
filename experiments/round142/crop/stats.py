import json,gzip,math,cmath
from collections import Counter
from pathlib import Path
z=json.load(open('scores.json'))
def raw(x,i):return complex(x[i],x[i+1])
def decide(y,m):
 return 3*round(cmath.phase(y*y)/(.4*math.pi))%5 if abs(y)>m*1e-12 and m>1e-6 else 5
def allok(a):
 return a[0]if len(set(a))==1 else 5
for mask in range(5):
 group=[v for v in z if v['mask']==mask]
 if len(group)<13:continue
 print('mask',mask,'Q retained',min(v['share']for v in group),max(v['share']for v in group),'Q drift',max(v['drift']for v in group))
 for mode in ['center','origin','corrected']:
  for part in [0,1]:
   ctl=[v[mode][part]for v in group if v['w']==5]
   act=[v[mode][part]for v in group if v['w']!=5]
   print(mode,part,'controls',*[sum(v[k][0]for v in ctl)for k in ('single','one','triple')],max(v['peak']for v in ctl),max(v['maxone']for v in ctl),'active wrong',*[sum(v[k][1]for v in act)for k in ('single','one','triple')],'active',[v['triple'][0]for v in act])
 D=[json.load(gzip.open(f'm{mask}_{k:02d}.gz'))for k in range(13)]
 for off in (10,25):
  sets=[];shares=[];packet=[];earliest=[];errors=[];joint=[]
  for k in range(1,6):
   r=D[k];w=(k-1)*2%5
   def call(t):
    return allok([decide(raw(r[t],i),r[t][i+2])for i in range(off,off+15,5)])
   hits={t for t in range(3,161)if all(call(u)==w for u in [t,t-1,t-2])}
   sets.append(hits)
   if not hits:continue
   j=min(hits);earliest.append(340+j);shares.append(min(r[j][6:8]))
   packet.append(sum(t>=60 and min(r[t][6:8])>=.5 for t in hits))
   if off==25:
    for t in hits:
     for i in range(25,40,5):
      x=raw(r[t],i)
      y=x-raw(D[0][t],i)-raw(D[k+6][t],i)+raw(D[6][t],i)
      errors.append(abs(x-y)/abs(x))
      joint.append(decide(y,r[t][i+2])==w)
  print('window',off,'earliest',earliest,'enclosed',shares,'late enclosed hits',packet,'common',sorted(t+340 for t in set.intersection(*sets)))
  if errors:print('overlay',max(errors),len(errors),'joint correct',sum(joint))
 if mask==4:
  for t in (3,79,160):print('trace',t,D[3][t][4:8])
  for off in (10,25):
   print('late strict counts',off)
   for k,r in enumerate(D):
    z=[allok([decide(raw(y,j),y[j+2]) for j in range(off,off+15,5)])for y in r]
    print(k,Counter(allok(z[t-2:t+1])for t in range(62,161)))
