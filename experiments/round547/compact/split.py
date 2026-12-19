import csv,numpy as np
from pathlib import Path
def measured(path,key,col='calibrated'):
 rows=csv.DictReader(open(Path(path)/'compact/timing.csv'))
 return np.array([float(row[col]) for row in rows if key is None or row['name']==key]).reshape(5,3)
def projected(base):
 return np.array([np.load(base+str(k)+'.npz')['net'] for k in range(5)])
def coeff(z,p,n,o):
 l=(p-n)/2
 q=(p+n)/2-z
 r=o-z
 return np.array([z,l,(q+r)/2,(q-r)/2])
prior='../../round540';new='../../round544'
pred=coeff(projected(new+'/tide/amp_0.0_140_'),projected(prior+'/tide/wide_140_'),projected(new+'/tide/amp_-1.0_140_'),projected('../tide/opposite_'))
for k in ['fixed','centered']:
 obs=coeff(measured(prior,'cut'),measured(prior,'mirror'),measured(new,'minus'),measured('..',None,k))
 print(k,'constant linear power cross')
 print('obs',obs.mean(1),'pred',pred.mean(1),'diff',(obs-pred).mean(1),'translation SD',obs.std(1))
 print('cross per j R88 measured, projected',obs[3,:,1],pred[3,:,1])
 print('ratio cross/power',obs[3].mean(0)/obs[2].mean(0),pred[3].mean(0)/pred[2].mean(0))
print('centered−fixed',measured('..',None,'centered')-measured('..',None,'fixed'))
