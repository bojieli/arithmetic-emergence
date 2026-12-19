from energy import *
import numpy as np
from math import *
f=3*sqrt(2)/pi*atan(1/sqrt(2));print('f',f)
rows=[]
for key,R,N,T,*args in panel():
 if not Path(key+'.json').exists():continue
 row=np.loadtxt(key+'.txt');m,A,B=np.fromfile(f'profile{R}.bin',count=3)
 E=row[11];J=row[33]+2*row[34]
 raw=(m*J-E)*B/A
 corr=f*(R/4.63519)/(.108513*N/2) if key.startswith('seed')else 0
 print(key,'m A tB E J raw correction adjusted adj_per_J',*['%.10g'%x for x in (m,A,B,E,J,raw,corr,raw-corr,(raw-corr)*A/J)])
 rows.append([R,N,raw,corr,raw-corr,(raw-corr)*A/J])
if rows:
 a=np.array(rows)
 for R in sorted(set(a[:,0])):
  b=a[(a[:,0]==R)&(a[:,3]>0)]
  if len(b)>1:
   print('volume',R,'uncorrected corrected span',np.ptp(b[:,2]),np.ptp(b[:,4]),'slope vs predicted',np.polyfit(b[:,3],b[:,2],1)[0])
 for seeded in (True,False):
  b=a[(a[:,0]>=32)&((a[:,3]>0)==seeded)]
  if len(b)<2:continue
  large=np.array([b[b[:,0]==R][-1] for R in sorted(set(b[:,0]))])
  xx=1/large[:,0]**2
  for col in [2,4,5]:print('fit',seeded,col,'slope intercept',*np.polyfit(xx,large[:,col],1))
