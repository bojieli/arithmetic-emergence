from run import inspect
from pathlib import Path
import numpy as np, json
a={}
for path in sorted(Path('.').glob('d*_*.json')):
 q=json.loads(path.read_text())
 row,_=inspect(q)
 a[path.stem]=row
B=[]
for key,row in sorted(a.items()):
 d,R,k=row['d'],row['R'],row['k']
 if k==0:continue
 ref=a[f'd{d}_{R}_0'];r=row['late'];s=ref['late']
 u=r['W'];y=r['phase']/s['phase']
 m=.3594356706798569;tB=2*m*(R/4.63519)**2/.108513
 x=1/(m*tB)
 z=np.sqrt(1-u*u)
 F=z**(-7)*(1+(d-1)*u*u)**4
 pred=(z-3*x*F)/(1-3*x)
 excess=(z-y)/(u*u)
 width=row['wratio']/ref['wratio']
 wratio=z**5/(1+(d-1)*u*u)**2
 B.append([R,k,d,u,y,z,pred,excess,12*d*x/(1-3*x),row['core'],row['width_ratio'],r['W']-row['first']['W'],r['point']/s['point'],row['balance'],width,wratio,row['damping_margin']])
print('R k d speed ratio sqrt model excess leading core RMS deltaSpeed point budget width prediction margin')
for v in sorted(B):
 print(*['%.7g'%x for x in v])
y=np.array(B)
if len(y):
 for R in [16,20,28]:
  z=y[(y[:,0]==R)&(y[:,2]!=2)]
  if len(z)==0:continue
  print('errors',R,len(z),np.median(abs(z[:,4]-z[:,5])),np.median(abs(z[:,4]-z[:,6])))
  for k in [.06,.10,.15]:
   zz=y[(y[:,0]==R)&(y[:,1]==k)]
   if len(zz)!=5:continue
   p=zz[zz[:,2].argsort()]
   print('gates',R,k,'ordered zero_better negative',np.all(np.diff(p[:,7])>0),abs(p[1,4]-p[1,5])<abs(p[3,4]-p[3,5]),p[0,7]<0)
