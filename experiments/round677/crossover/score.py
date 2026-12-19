import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
def parse():
 data={};target={}
 for line in Path('cross.txt').read_text().splitlines():
  a=line.split()
  if a[:3]==['cross','1','800']:target[int(a[3])]=float(a[4])
 for f in ['direct.txt','extra.txt']:
  for line in Path(f).read_text().splitlines():
   if not line.startswith('CHECK'):continue
   w,guess,chi,k,g0,g1,g=map(float,line.split()[1:])
   mode=np.argmin(abs(chi-np.array([.028,.004,.054])))
   data.setdefault(w,{})[mode]=(g0,g1,g)
 for i in range(4):
  samples=[]
  for w,v in sorted(data.items()):
   if i in v and abs(w-target[i])<.00031: samples.append((w,np.log(v[i][0]/v[i][1])))
   if i==3 and 1 in v and 2 in v:samples.append((w,np.log(v[2][2]/v[1][2])))
  print('samples',i,np.round(samples,8))
  x,y=np.array(samples).T
  if len(x)<2 or min(y)*max(y)>0:continue
  z=PchipInterpolator(x,y);root=brentq(z,x[0],x[-1])
  print('cross',i,target[i],root,root-target[i],'linear',np.interp(0,y,x))
if __name__=='__main__':parse()
