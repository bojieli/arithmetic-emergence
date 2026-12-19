import numpy as np
from pathlib import Path
a=np.loadtxt('../../round654/formation/gaussian_1e-05_.05.txt',max_rows=141)
for f in sorted(Path('.').glob('l*.txt')):
 x=np.loadtxt(f,ndmin=2)
 assert np.array_equal(x[:,0],np.arange(len(x))*50)
 b=x[::10];t=x[:,0]
 er=abs(b[:,1:4]-a[:len(b),5:8]*4*np.pi)
 print(f,'end',t[-1],'archive error',er.max(axis=0))
 if 'h1_dt.05' in str(f):assert er.max()<1e-6
 y=x[t>=30000]
 if not len(y):continue
 print('background 30-40k mean E50 E100 E150',np.mean(y[:200,1:4],axis=0))
 q=y[:,4:7]/y[0,4:7]
 print('launch',y[0,4:7],'peaks',q.max(0),'at',y[q.argmax(0),0])
 print('block end / median amplitude relative to launch at r50 100 300 / displacement radial derivative overlap min median / mean E100')
 for k in range(1,len(y)//100+1):
    u=y[(k-1)*100:k*100]
    print(30000+5000*k,np.median(q[(k-1)*100:k*100],axis=0),min(u[:,7]),np.median(u[:,7]),np.mean(u[:,2]))
 if len(y)==801:
    ratio=np.median(q[700:800],axis=0)/np.median(q[:100],axis=0)
    print('late/early',ratio,'flag',ratio[1]>10 and np.median(q[600:800,1])>np.median(q[400:600,1]))
    for i in [0,200,400,600]:
        print('10k start, log slope',30000+i*50,np.polyfit(y[i:i+200,0],np.log(q[i:i+200,1]),1)[0])
