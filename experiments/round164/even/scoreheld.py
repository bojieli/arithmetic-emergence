from holdout import jobs
from pathlib import Path
import json,cmath,math
H={}
for k,j in jobs():
 t,x=json.loads(Path(k+'.json').read_text())
 assert t==list(j)
 H[k]=x
for name,idx,t,gate in [('mean',5,3,1e-8),('clock',3,5,1.024e-9),('mean original',5,3,1e-12),('clock original',3,3,1.024e-9)]:
 def z(key):return complex(*H[key][t][idx:idx+2])
 def read(k,b):
  A=z(k);B=z('h0_'+str(b))
  return round(cmath.phase(A*B.conjugate())*3/math.pi)%6 if min(abs(A),abs(B))>gate else 6
 labels=[read('h1_'+str(b),b) for b in range(6)]
 ctl=[read('h-1_'+str(b),b)for b in range(6)]
 c2=[read('h1_absent',b)for b in range(6)]
 print(name,labels,'correct',sum(b==y for b,y in enumerate(labels)),'false triggers',sum(y!=6 for y in ctl)+any(y!=6 for y in c2),'controls',ctl,c2,'min active',min(abs(z('h'+str(a)+'_'+str(b)))for a in [0,1]for b in range(6)),'max omitted',max(abs(z(y))for y in H if y.startswith('h-')or y.endswith('absent')))
