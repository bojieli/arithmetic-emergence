from run import *
import cmath
from collections import Counter
Q={}
for key,j in J.items():
 path=Path(key+'.json')
 if path.exists():
  job,r=json.loads(path.read_text())
  assert tuple(job)==j
  Q[key]=r
 elif len(sys.argv)==1:raise ValueError(key)
def ev(x,y,m,want):
 cut=(1.024e-9,1e-12)[m]
 z=complex(*x[3+2*m:5+2*m])
 v=complex(*y[3+2*m:5+2*m])
 phase=cmath.phase(z*v.conjugate())/D
 pred=round(phase)%6
 ok=min(abs(v),abs(z))>cut
 return dict(label=pred if ok else 6,bare=pred,doubled=round(2*phase)%6 if ok else 6,err=math.remainder(phase-want,6)if want!=6 else None,minAmp=min(abs(v),abs(z)),angle=phase)
def compare(i,j,t,m,want):
 return ev(Q[i][t],Q[j][t],m,want)
stats={}
for m in [0,1]:
 name=['clock','mean'][m]
 cells={}
 for t in range(9):
  labels=[];errors=[];res={}
  for b in range(6):
   row=[]
   for a in range(6):
    i=f'{a}{b}';j=f'0{b}'
    if j not in Q or i not in Q:continue
    p=a*b%6
    v=compare(i,j,t,m,p)
    labels.append((p,v));res[i]=v
    row.append(str(v['label'])if v['label']!=6 else '.')
   if t==3:print(name,'b',b,'data',''.join(row),'expected',''.join(str(a*b%6)for a in range(6)))
  if not labels:continue
  counts=Counter('ok'if p==v['label']else 'blank'if v['label']==6 else 'wrong'for p,v in labels)
  print(name,t/2+28,counts,'without gate',sum(p==v['bare']for p,v in labels),'maxerr',max(abs(v['err'])for p,v in labels),'minamp',min(v['minAmp']for p,v in labels))
  cells[t]=res
 stats[name]=cells
 for i,j,p in [('control31','control01',6),('control3-1','01',6),('control-11','01',6),('control-1-1','01',6),('drift','01',3),('phase1','phase0',3),('fine3','fine0',3)]:
  if i not in Q or j not in Q:continue
  v=[compare(i,j,t,m,p)for t in range(9)]
  print(name,i,j,p,v[3],''.join(str(x['label'])for x in v))
  stats[name][i]=v
Path('scores.json').write_text(json.dumps(stats,indent=1))
