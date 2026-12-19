import csv,numpy as np
from pathlib import Path
root=Path('../../round540/compact')
J=[0,1,2,-2,-1]
keys={'minus':-1.,'half':.5}
shells=[80,88,96]
def timing(k):
    rows=list(csv.DictReader(open(root/'timing.csv')))
    return np.array([float(x['calibrated']) for x in rows if x['name']==k]).reshape(5,3)
def angles(k):
    z=[]
    for j in J:
        q=np.load(root/'data'/f'w_b_260_{j}_{k}_2_0.05_1100.npz')
        z.append(q['boost_64_2']/q['boost_64_0'])
    return np.array(z)
if __name__=='__main__':
    y0,y1=map(timing,['cut','mirror'])
    z0,z1=map(angles,['cut','mirror'])
    m=(y1-y0).mean(axis=0)
    for k,a in keys.items():
        y=y0+a*(y1-y0-m)+a*a*m
        print(k,y[:,1],y.mean(0),y.std(0))
        np.savez_compressed(k+'.npz',net=y,angle=z0+a*(z1-z0))
