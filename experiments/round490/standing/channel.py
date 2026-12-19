from score import *
import numpy as np
for name in ['stand','ell001','ell01','ell05','rotate','odd','strong','w','y2','rotatehalf','native','neutral','neutralhalf']:
    file=Path('data/'+name+'.txt')
    if not file.exists():continue
    y=read(file)
    print(name,'fractions in k0, |1|, |2|, lowest k0, lowest |2|, maximum core')
    for t in range(0,int(y[-1,0])-4999,5000):
        z=y[(y[:,0]>=t)&(y[:,0]<t+5000)]
        q=z[:,7:12].sum(axis=0);lo=z[:,12:17].sum(axis=0)
        print(t,*('%.5g'%v for v in [q[0]/q.sum(),(q[1]+q[4])/q.sum(),(q[2]+q[3])/q.sum(),lo[0]/q[0],lo[2:4].sum()/q[2:4].sum(),z[:,1].max()]))
