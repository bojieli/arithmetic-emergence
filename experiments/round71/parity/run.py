from pathlib import Path
from itertools import islice
from math import log,atan2,remainder,pi
import json
def load(lines):
 out={}
 for l in lines:
  if l.startswith('phase'):
   _,age,v,u,p=l.split()
   if float(v)!=.35:break
   age=int(age)
   angle=atan2(-float(p),float(u))
   continue
  v,u,N,m,t,a,b,o,c,x,y,H,L,F,G=map(float,l.split())
  out.setdefault((age,m,a),[]).append([u,x,y,H,L,F,G,angle])
 return out
def margin(D,key):
 age,m,a=key
 return min(log(r[4]/max(r[3]*.5,2*r[5],2*r[6],q[4])) for r,q in zip(D[key][239:300],D[age,1,a][239:300]))
with open('../../round70/phase/samples.txt') as f:base=load(f)
with open('samples.txt') as f:
 ctrl=load(islice(f,10802))
 neg=load(f)
assert len(ctrl)==18 and len(base)==len(neg)==144
assert all(len(r)==600 for d in [base,neg,ctrl] for r in d.values())
for k,r in ctrl.items():
 for a,b in zip(r,base[k]):
  assert a[0]==-b[0] and a[1:7]==b[1:7]
rows=[]
for k,r in neg.items():
 age,m,a=k
 if m:continue
 angle=r[0][-1]
 assert abs(abs(angle-base[k][0][-1])-pi)<1e-12
 near=min((z for z in base if z[1:]==k[1:] and abs(z[0]-age)>=10),key=lambda z:abs(remainder(angle-base[z][0][-1],pi)))
 comparisons=[]
 for key in (k,(age,1,a)):
  d=base[key];e=neg[key]
  comparisons.append(dict(absolute=[max(abs(x[i]-y[i]) for x,y in zip(d,e)) for i in range(3,7)],relative=[max(abs(x[i]-y[i])/max(x[i],y[i],1e-24) for x,y in zip(d,e)) for i in range(3,7)]))
 x,y,z=margin(base,k),margin(neg,k),margin(base,near)
 rows.append(dict(age=age,a=a,nearby=near[0],base=x,reverse=y,later=z,changed=(x>0)!=(y>0),changed_later=(x>0)!=(z>0),comparisons=comparisons))
print('exact controls',len(ctrl)*600,'reversal changes',sum(x['changed'] for x in rows),'age changes',sum(x['changed_later'] for x in rows))
print('mean absolute margin changes',*[sum(abs(x['base']-x[k]) for x in rows)/48 for k in ('reverse','later')])
Path('results.json').write_text(json.dumps(rows,indent=1))
