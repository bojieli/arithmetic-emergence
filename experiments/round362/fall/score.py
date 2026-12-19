import numpy as np
from itertools import product
all_data={}
for line in open('field.txt'):
 values=line.split()
 law,r,j,d=values[:4]
 sig,g,k,pad=map(float,values[4:8])
 z,*observed=map(float,values[8:])
 all_data[law,int(r),int(j),d,sig,g,k,pad]=np.array([z]+observed)
def frame(law='L7',s=160,g=5e-6,k=1024,pad=720):
 return np.array([all_data[law,r,j,d,s,g,k,pad] for r,j,d in product([1,2],range(5),['X','W'])])
print('observed acceleration X W by r j, sigma=160 T=320')
for i,(r,j) in enumerate(product([1,2],range(5))):
 x=frame()[i*2:i*2+2,3]
 print(r,j,*x)
for law in ['L7','L3','L2','L1','unit']:
 v=frame(law)
 ratio=v[::2,3]/v[1::2,3]
 print(law,'X/W min max',min(ratio),max(ratio),'max extrapolation error',max(abs(v[:,0]-v[:,3])))
for w in [4,10,40,80,160]:
 v=frame(s=w)
 print('L7 width error t=80,160,320',w,*np.max(abs(v[:,1:4]-1),axis=0),'range at 320',min(v[:,3]),max(v[:,3]))
for key,w in [('reversed',frame(g=-5e-6)),('stronger',frame(g=1e-5)),('degrees',frame(k=1536)),('padding',frame(pad=1440))]:
 print(key,'max change at 80,160,320',*np.max(abs(w[:,1:4]-frame()[:,1:4]),axis=0))
print('zero max absolute comparison',np.max(abs(frame(g=0)[:,1:4])))
