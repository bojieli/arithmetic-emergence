import sys,numpy as np
sys.path.insert(0,'../../round1156/refine')
from factorial import *
k=2
W,v,m=mode(k);s=np.sqrt(1-v*v);T=t*s
def get(grid):
 p,q=zip(*(read(k,path) for path in cases[k][grid]))
 return p,list(q)
(a,b),u=get(0)
(c,d),x=get(2)
assert all(r['usable'] and r['hit']>=20 and r['E100']>.7 for r in u+x)
write('sensors',u+x)
A=inv(a,b);C=inv(c,d)
R=angle(np.fromfile('../../round1149/joint/radial05.bin').reshape(8001,10),2)[1]
def slope0(p,q,n):return (q[n]/p[n]/s-1)*1e6
for n in [10,50,100,500,1000,2000]:
 print('through',n,'coarse fine shift ppm',slope0(a,b,n),slope0(c,d,n),slope0(c,d,n)-slope0(a,b,n))
def freq(h):
 k=m*v/s
 z=np.sin(k*h/2)**2
 return 2/.05*np.arcsin(.025*np.sqrt(m*m+4*z*(1+z/3)/h**2))-k*v
rest=2/.05*np.arcsin(.025*m)
print('free wave frequency shift',(freq(.5)-freq(1))/rest/s*1e6)
for p,q in [(a,b),(c,d)]:
 print('lab slope',(slope(q)/slope(p)/s-1)*1e6,'matched slope',(slope(q)/slope(np.interp(T,t,p))-1)*1e6)
rows=[]
for label,e in [('coarse',A-T),('fine',C-T),('difference',C-A),('radial_change',inv(R,d)-C)]:
 for gap in [1000,3000]:
  row=stats(e,T,gap)
  j=t[2000+int(np.ceil(gap/s)):]
  for key,sign in [('low',-1),('high',1)]:
   z=sign*(e-row[key]*1e-6*T)
   assert abs(max(z[j]-np.minimum.accumulate(z[2000:])[:len(j)]))<1e-8
  rows.append(dict(label=label,gap=gap,**row))
  print(label,gap,row['worst'],row['whole'],row['i'],row['j'],row['rms'])
write('intervals',rows)
