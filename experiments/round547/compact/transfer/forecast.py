import csv,numpy as np
from pathlib import Path
J=[0,1,2,-2,-1]
settings={'one':(1.,0.),'unequal':(.5,-1.)}
def get(path,key,col='calibrated'):
 rows=csv.DictReader(open(Path(path)/'timing.csv'))
 return np.array([float(row[col]) for row in rows if key is None or row['name']==key]).reshape(5,3)
if __name__=='__main__':
 prior='../../../round540/compact';signed='../../../round544/compact'
 z=get(prior,'cut');p=get(prior,'mirror');n=get(signed,'minus');o=get('..',None,'centered')
 F=(p-n)/2;P=((p+n)/2+o)/2-z;C=((p+n)/2-o)/2
 q=[np.load(f'../data/b_260_{j}_opp_2_0.05_1100.npz') for j in J]
 for label,(L,R) in settings.items():
    y=z+F*(L+R)/2+P*(L*L+R*R)/2+C*L*R
    print(label,y[:,1],y.mean(0),y.std(0))
    np.savez_compressed(label+'.npz',y=y,independent=y-C*L*R,**{k:np.array([a[k] for a in q])*(R-L)/2 for k in ('x','v')})
