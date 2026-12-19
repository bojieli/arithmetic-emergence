from score import floor
import numpy as np
d=np.genfromtxt('finite.txt',names=True)
print('h state Kgap Wrms Wmax gapmin')
for h in [0,.02,.04]:
 z=d[d['h']==h]
 a={}
 for m in [0,1,2]:
    r=z[z['state']==m]
    gap=(1+r['neutral'])**2-1
    a[m]=np.c_[gap,r['Wrms'],r['Wmax']]
    print(h,m,*np.median(a[m],axis=0),min(r['gap']))
 print('relaxed below initial',np.sum(a[2]<a[0],axis=0),'below random',np.sum(a[2]<a[1],axis=0))
 for i in range(3):
    print('R821 seed',i,'initial/relaxed Kgap Wrms Wmax',a[0][i],a[2][i])
