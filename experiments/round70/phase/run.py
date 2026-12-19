from pathlib import Path
from statistics import mean
from math import sqrt,log,remainder,tau,atan2,sin,cos,pi
from cmath import phase
import json
def slope(y):
 c=(len(y)-1)/2
 return sum((i-c)*v for i,v in enumerate(y))/sum((i-c)**2 for i in range(len(y)))
def rate(d):
 y=[p[0] for p in d]
 return 5/slope([j+y[j-1]/(y[j-1]-y[j]) for j in range(60,600) if y[j-1]<0<=y[j]])
angles={}
records={}
for line in Path("samples.txt").open():
 if line.startswith('phase'):
  _,age,nom,x,y=line.split()
  age=int(age)
  angles[float(nom),age]=atan2(-float(y),float(x))
  continue
 v,u,N,m,t,a,b,o,c,x,y,T,L,F,G=map(float,line.split())
 assert v==float(nom) and b==1 and N==6000
 z=complex(x,y)
 d=records.setdefault((v,age,m,a),[])
 assert t==len(d)+1
 d.append((u,remainder(c-o,300),abs(z)>1e-24 and 3*round(phase(z)*5/tau)%5==a%5,T,L,F,G))
assert len(angles)==64 and len(records)==576 and all(len(d)==600 for d in records.values())
def fit(rows):
 x=[cos(2*r['phase']) for r in rows];y=[sin(2*r['phase']) for r in rows];z=[r['margin'] for r in rows]
 def cov(a,b):return mean(i*j for i,j in zip(a,b))-mean(a)*mean(b)
 a,b,c,d,e=cov(x,x),cov(x,y),cov(y,y),cov(x,z),cov(y,z)
 D=a*c-b*b;assert D>.01
 A=(d*c-b*e)/D;B=(a*e-b*d)/D
 return [mean(z)-A*mean(x)-B*mean(y),A,B,mean(z)]
data=[]
for v in [.35,.23,.40]:
 for age in range(281,312,2):
  for a in range(3):
   r=records[v,age,0,a];g=records[v,age,1,a]
   speed=5*slope([x[1] for x in r[59:]])
   err=rate(r)/rate(records[0,age,0,a])/sqrt(1-speed**2/1.01)-1
   assert all(abs(x[1])>10 for x in r[239:300])
   margin=min(log(x[4]/max(x[3]/2,2*x[5],2*x[6],q[4])) for x,q in zip(r[239:300],g[239:300]))
   hit=sum(x[2] for x in r)
   data.append(dict(v=v,age=age/5,a=a,phase=angles[v,age],margin=margin,error=err,decode=hit,passed=margin>0 and abs(err)<=.001 and hit==600))
coef=[fit([r for r in data if r['v']==.35 and r['a']==a]) for a in range(3)]
for r in data:
 C,A,B,M=coef[r['a']]
 r['predict']=C+A*cos(2*r['phase'])+B*sin(2*r['phase'])
 r['constant']=M
def groups(v):
 return [data[i:i+3] for i in range(0,len(data),3) if data[i]['v']==v]
best=max(groups(.35),key=lambda g:min(r['margin'] for r in g))
for v in [.35,.23,.40]:
 g=groups(v);s=[r for rows in g for r in rows]
 selected=min(g,key=lambda b:abs(remainder(b[0]['phase']-best[0]['phase'],pi)))
 print(v,'clock',sum(abs(r['error'])<=.001 for r in s),'correct',sum(r['decode'] for r in s),'joint',sum(r['passed'] for r in s),'full',sum(all(r['passed'] for r in b) for b in g),'min phase offset',abs(remainder(selected[0]['phase']-best[0]['phase'],pi)),selected[0]['age'],[r['passed'] for r in selected])
 print('RMSE model/constant',*[sqrt(mean((r['margin']-r[k])**2 for r in s)) for k in ['predict','constant']])
Path('results.json').write_text(json.dumps(dict(coef=coef,rows=data),indent=1))
