import sys,numpy as np
from score import get
for n in sys.argv[1:]:
 cfg,a,y,m,A,B=get(n)
 assert abs(a[0,21]/a[0,11])<1e-6 and a[0,6]==0
 for lo,hi in [(600,800),(1400,1600),(3000,3200)]:
  if a[-1,0]<hi:break
  b=(a[:,0]>=lo)&(a[:,0]<=hi)
  print(n,hi,'core,min,max,2R,act,export,err',*['%.6g'%x for x in (y['ene1'][b].mean(),y['ene1'][b].min(),y['ene1'][b].max(),y['ene2'][b].mean(),y['core'][b].mean(),y['export'][b][-1],max(abs(y['energy_err'])))])
