from analysis import *
from origin import estimate
from origincases import geometry
from statistics import median
from math import ceil
v=json.loads(Path('validation.json').read_text())['transform']
tail=v['tail']
def alias(g,x,first):
 m=ceil(x/5)
 p=g['w'][0]/6
 val=0
 for z,r in v['poles'][1:]:
  a=7.5/z
  val+=r/(z-7.5)*(a*p/(1-a*(1-p)))**m
 return val+tail+(2e-24 if first else 1e-25)
def robustitive(y,d,eps):
 bound=eps*(1-exp(-56))/(1-exp(-.08))
 for sign in (-1,1):
  x=estimate([u+sign*bound*(-1)**i for i,u in enumerate(y)])
  if x is None or round(x[0])!=d:return False
 return True
def tolerance(y,d):
 lo=0;hi=min(y)
 for _ in range(47):
  b=(lo+hi)/2
  if robustitive(y,d,b):lo=b
  else:hi=b
 return lo
point=read('check.txt');H=read('origincheck.txt')
clouds=json.loads(Path('clouds.json').read_text())
rows={}
for g in geometry():
 k=g['name'];d=g['dim']
 h=H[k]
 b=[max(alias(g,r-x,i==0)/s[i] for (_,x),s in h.items()) for i,r in enumerate([120,240,360,480])]
 y=dict(budget=b)
 if k in point and d==2:
  y['spacing']=[raw([x-z for x,z in zip(point[k][0,0],point[k][i,0])]) for i in range(1,6)]
 if k.startswith('h'):
  ls=[]
  for q in clouds[k]:
   norm=sum(a[0] for a in q['atoms'])
   signal=[z/norm for z in weight(h,q['atoms'])]
   ls.append(tolerance(signal,d))
  y['threshold']=ls
 rows[k]=y
for d in range(2,5):
 x=[e for k,y in rows.items() if k.startswith('h'+str(d)) for e in y['threshold']]
 print(d,summary(x))
print('budget',list(map(max,zip(*(y['budget'] for y in rows.values())))))
Path('gain.json').write_text(json.dumps(rows,indent=1)+'\n')
