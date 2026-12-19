from pathlib import Path
import numpy as np,csv
out=[]
for r in csv.DictReader(open('pairs.csv')):
 if (r['h'],r['dt'])!=('1.25','0.05'):continue
 family,case=r['family'],r['case']
 def read(mode):return np.load(f"curvature/{family}_{mode}_{case}_900_1.25_0.05.npz")
 a,b=read('rest'),read('motion')
 for name,j in [('noisy',0),('fixed',1)]:
  for i,sigma in enumerate(a['s']):
   row=dict(family=family,case=case,track=name,sigma=sigma,retained=int(r['loc_pass']))
   for slot in [1,2]:
    p=[]
    for src,kind in [(a,'rest'),(b,'motion')]:
     v=src['curv'][:,j,i]
     q=v[slot]/v[0]
     row[kind+str(slot)]=np.median(q)
     p.append((q>=.25)&(v[0]>0)&(v[slot]>0))
    hit=p[0]&p[1]
    row['positive'+str(slot)]=int(hit.sum())
    row['correct'+str(slot)]=int(sum(hit==row['retained']))
   out.append(row)
   if i==0 and j==0:print(family,case,row['retained'],round(row['rest2'],5),round(row['motion2'],5),row['positive1'],row['positive2'])
with open('curvature.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
for mode in ['noisy','fixed']:
 for s in a['s']:
  t=[r for r in out if r['track']==mode and r['sigma']==s]
  print(mode,s,'correct of',len(t)*32,*[sum(r['correct'+str(j)] for r in t) for j in (1,2)],'late failures',[(r['family'],r['case'],32-r['correct2']) for r in t if r['correct2']<32])
