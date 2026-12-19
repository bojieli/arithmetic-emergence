import numpy as np
for lo in [40,60]:
 def read(*files):
  data={}
  for f in files:
   for line in open(f+'/latest.log'):
    if line.startswith(str(lo)+' seed'):
     p=line.split();x=np.array(p[-6:],float)
     data[p[1]]=[abs(x[2]),x[3],abs(x[4])]
  return data
 old=read('../../round821/relaxed','../../round827/transfer')
 new=read('.')
 for j in [0,1]:
  Z=np.array([[old[f'seed{i}0'],new[f'seed{i}{j}']] for i in range(8) if f'seed{i}{j}' in new])
  if len(Z)==0:continue
  good=(Z[:,1]-Z[:,0])*[-1,1,-1]>0
  print(lo,j,len(Z),'medians error ball speed',np.median(Z,axis=0),'improved',good.sum(0),'joint',good[:,:2].all(1).sum())
