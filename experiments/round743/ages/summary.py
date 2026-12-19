import numpy as np
rows=[line.split() for line in open('results.log')]
rho=.6628290166
for h in ['.016','.008','.004','.002']:
 for xy in (False,True):
  obs=np.array([[float(a[i]) for i in (9,12)] for a in rows if a[0]=='k' and a[4]==h and (a[5]=='3')==xy])
  ages=np.array([[float(a[i]) for i in (4,5,6)] for a in rows if a[0]=='age' and a[2]==h and (a[3]=='3')==xy])
  assert len(obs)==len(ages)==(2 if xy else 6)
  print(h,xy,'max ratio errors',abs(obs-rho).max(axis=0),'inverted',abs(ages[:,:2]-rho).max(axis=0),'age',ages[:,2].max())
