import numpy as np
for lo in [40,60]:
 pairs=[]
 for folder in ['../../round821/relaxed','.']:
  data={}
  for s in open(folder+'/latest.log'):
   p=s.split()
   if s.startswith(str(lo)+' seed'):
    # [window,tag,v,restV,rate,err,retained,inferred-neutral,errC,...]
    a=np.array(p[-6:],float)
    data[p[1]]=[abs(a[2]),a[3],abs(a[4]),abs(a[5])]
  for i in range(9):
   if all(f'seed{i}{j}' in data for j in range(2)):
    pairs.append([data[f'seed{i}{j}'] for j in range(2)])
 for tag,s in [('replication',pairs[3:]),('pooled',pairs)]:
  if not s:continue
  z=np.array(s)
  d=(z[:,1]-z[:,0])*[-1,1,-1,-1]
  print(lo,tag,len(s),'medians err ball speed errC',np.median(z,axis=0),'improved',(d>0).sum(0),'joint',np.all(d[:,:2]>0,axis=1).sum())
