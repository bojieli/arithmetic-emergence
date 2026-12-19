from pathlib import Path
import numpy as np
for v in (0,31):
 n=f't1_12_250_{v}_0'
 a=np.loadtxt(n+'.dat')
 b=np.loadtxt(n+'.sym')
 if len(b)!=421:continue
 assert a.shape==b.shape and np.array_equal(a[:,0],b[:,0])
 for name,z in [('forward',a),('split',b)]:
    x=z[:,63]/z[:,11]
    print(v,name,'start end maxabs slope',x[0],x[-1],abs(x).max(),np.polyfit(z[210:,0],x[210:],1)[0])
 for i in [11,33]:
    print('column',i,'max relative to peak',abs(a[:,i]-b[:,i]).max()/abs(a[:,i]).max())
