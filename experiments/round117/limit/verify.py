from run import *
from decimal import Decimal as Q,getcontext
getcontext().prec=60
r=Q('.41524542946407314085609063793194413791045534166494')
d=-r.ln()/250
eta=d+(1+d*d).sqrt()
C=25*(eta-r)-Q('.2')
A=(5*(1+C+25*(r-1))).exp()
G=[2/(1+eta),2*eta/(1+eta)]*1
G+=G[::-1]
def phase(l,x,offset=Q(0)):
 def step(u,v):
  for U,z in zip([A,r*A,-r*A,-A],G):
   t=(abs(U).ln()-4)/5+offset
   u,v=(2+(t-l*(1-Q('.002')*x*z))/25)*u-v,u
  return u,v
 q=(step(1,0)[0]+step(0,1)[1])/2
 return 2*asin(sqrt(float(1-q)/2))/.8
rows=[]
for z in json.load(open('results.json')):
 if 'l' not in z:continue
 l=Q(str(z['l']));p=Q('1e-4')
 H=phase(l,0)/z['e']
 B=(phase(l,p)-phase(l,-p))/(2*float(p)*z['e'])
 dH=phase(l,0,12*(1+Q('.20890894205034952'))-C)/z['e']
 rows.append([abs(H/z['H']-1),abs(B/z['B']-1),abs(dH/H-1)])
print(len(rows),list(map(max,zip(*rows))))
Path('checks.json').write_text(json.dumps(rows,indent=1))
