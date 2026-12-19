import json,math,cmath
from pathlib import Path
D=math.tau/6
def field(k,t,mode):
 row=json.loads(Path(k+'.json').read_text())[1][t]
 i=3+2*mode
 return complex(row[i],row[i+1])
s=json.loads(Path('scores.json').read_text())
for m,name in enumerate(('clock','mean')):
 for t in range(9):
  r=s[name][str(t)]
  print(name,28+.5*t,'wrong',[(p,z['label'])for p,z in r.items()if z['label']!=6 and z['label']!=int(p[0])*int(p[1])%6])
 print('primary doubled symbols',name)
 for b in range(6):
  v=[s[name]['3'][f'{a}{b}']for a in range(6)]
  print(b,[x['doubled']for x in v],[x['label']for x in v])
 for t in (3,5,7):
  for b in (1,2,3,4,5):
   n=6//math.gcd(6,b)
   f=[field(f'{a}{b}',t,m)for a in range(n)]
   c=sum(v*cmath.exp(-1j*D*a*b)for a,v in enumerate(f))/n
   err=max(abs(v-c*cmath.exp(1j*D*a*b))for a,v in enumerate(f))/abs(c)
   print('mode',name,28+t*.5,b,'launches',n,'carrier magnitude',abs(c),'max residue ratio',err)
