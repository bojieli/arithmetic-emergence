from test import *
# Track the same eigenvalue continuously via its ordering in the two real roots.
# If the two roots cross or become complex this comparison cannot assign a mode.
out=[]
for z in json.load(open('results.json')):
 e=D(str(z['e']));p=z['p']
 from math import sin
 q=float(e)*p*.2
 l=e*e*D(str(z['m']))+4*K*e*e*D(str(sin(.5*q)))**2+4*(1+K-K*e*e)*D(str(sin(2.5*q)))**2
 a,b=1+eta-dt*l,1+1/eta-dt*l
 target=1+((a*b)**2-(a+b)**2)/2
 Y,X,_=transfer(l,e,0,'zero')
 sign=1 if 2*target>Y else -1
 for rule in ['zero','old','new']:
  for s in [-1,1]:
   ds=[]
   for j in range(1,33):
    y,x,_=transfer(l,e,D(str(z['P']))*s*j/32,rule)
    ds.append(x)
   out.append([float(min(ds)),sign,int(2*target>y)*2-1])
print(len(out),min(x[0] for x in out),sum(x[1]!=x[2] for x in out))
Path('branches.json').write_text(json.dumps(out))
