from cmath import exp,phase
from math import tau
import json
from pathlib import Path
def harmonic(z):return sum(x*exp(-1j*tau*j/5)for j,x in enumerate(z))/5
ref=json.load(open('example.json'))
data={}
for line in open('table.txt'):
 q,a,b,g,n,*x=map(float,line.split())
 data[int(q),int(a),int(b),g,int(n)]=x
assert len(data)==336
for b,x in ref.items():
 print('full',b,max(abs(y-z)for y,z in zip(data[2,2,int(b),.032,1],x)))
 assert max(abs(y-z)for y,z in zip(data[2,2,int(b),.032,1],x))<1e-14
rows=[]
for q in [2,1,-1]:
 for a in range(1,5):
  for n in [1,2,4,8,16,32,64,128,256,512,1024,-256,-512]:
   def h(b,t,g=.032):return harmonic(data[q,a,b,g,t])
   c=h(0,n)
   E=h(0,-512)
   out=h(3,n)/c
   y=round(phase(out)*5/tau)%5
   assert y==a*3*pow(q,-1,5)%5
   assert abs(h(0,256,0))<1e-12
   rows.append(dict(q=q,a=a,n=n,sig=abs(c),rel=abs(c/E-1),output=y,delta=abs(out-exp(1j*tau*y/5))))
for n in (1,32,128,512,1024,-256,-512):
 z=[x for x in rows if x['n']==n];print(n,min(t['sig']for t in z),max(t['sig']for t in z),max(t['rel']for t in z),max(t['delta']for t in z))
for x in rows:
 if (x['q'],x['a'],x['n'])in [(2,2,1),(2,2,1024),(2,2,-512)]:print(x)
Path('scores.json').write_text(json.dumps(rows,indent=1))
z={}
for line in open('profile.txt'):
 n,t,b,*y=map(float,line.split());z[int(n),int(t),int(b)]=harmonic(y)
for n in [1,2,4,8,16,32,64,128,256,512,1024]:
 print(n,*[f'{abs(z[n,t,0]):.5g}'for t in range(4)])
assert max(x['rel']for x in rows if x['n']==1024)<.0002
assert abs(z[128,2,0])<1e-12 and abs(z[1024,1,0])>1e-6
assert len(z)==88
for n in [32,64,128,256,512,1024]:
 assert abs(n**3*abs(z[n,2,0])/1.338e-6-1)<.01
 assert abs(n*abs(z[n,3,0])/1.330e-6-1)<.01
