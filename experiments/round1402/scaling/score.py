from pathlib import Path
import csv,collections,statistics
out=[];groups=collections.defaultdict(list)
def push(run,h,d,beta,eps,obs,t):
 for p in (0,1,3):
  pred=(27027 if eps==0 else 22210)*(.5/beta)**p
  row=dict(run=run,h=h,dt=d,beta=beta,eps=eps,observed=obs,horizon=t,power=p,prediction=pred,error=abs(min(pred,t)-(t if obs is None else obs))/t,relative=None if obs is None else abs(pred/obs-1),correct=(pred<=t)==(obs is not None))
  groups[run,h,d,eps,p].append(row);out.append(row)
control={}
for run,name in [(1379,'onset'),(1361,'onset')]:
 f=Path(f'../../round{run}/{name}/summary.csv')
 with f.open() as stream:rows=list(csv.DictReader(stream))
 for x in rows:
  h,d,e=(float(x[k]) for k in ('h','dt','eps'))
  if e not in (0,.006):continue
  if run==1379:
   if float(x['noise'])!=1e-6:continue
   obs=x['charge']
   push(run,h,d,float(x['beta']),e,float(obs) if obs else None,30000)
  else:
   if e==0:assert control.setdefault((h,d),x['cross'])==x['cross']
   if int(x['seed'])!=158:continue
   push(run,h,d,1,e,float(x['cross']) if x['cross'] else None,15000)
print(len(out)//3,'of 54 cases')
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
for key,g in sorted(groups.items()):
 rel=[x['relative'] for x in g if x['relative']!=None]
 print(*key,len(g),'mean clipped, correct, observed, worst relative',statistics.mean(x['error'] for x in g),sum(x['correct'] for x in g),len(rel),max(rel,default=None))
