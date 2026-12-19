import numpy as np
for n in ['base','wide','holdout']:
 ds=[128,160,192]+([240] if n=='holdout' else [])
 data=[]
 for D in ds:
  if D==240:p='holdout/tholdout_240'
  elif D==192 and n!='base':p='imagecheck/twide_192'
  else:p=f'pairbudget/tmain_{D}'
  b,a,c=[np.loadtxt(f'{p}_{s}.dat') for s in [0,1,-1]]
  h=b[:,0]-D;m=h>=48
  v=((b[:,20]-b[:,21])-.5*(a[:,20]+c[:,20]))/b[0,17]
  acc=[np.polyfit(h[m],v[m],1)[0]]
  for i in [5,1]:
   x=(b[:,i+1]-b[:,i+9])/(b[:,i]+b[:,i+8])-.5*(a[:,i+1]/a[:,i]+c[:,i+1]/c[:,i])
   acc.append(2*np.polyfit(h[m],x[m],2)[0])
  data.append(acc)
 print(n,'coefficient momentum, 3R, 2R',np.array(data)*np.array(ds)[:,None]**2)
 print('powers',-np.polyfit(np.log(ds),np.log(data),1)[0])
