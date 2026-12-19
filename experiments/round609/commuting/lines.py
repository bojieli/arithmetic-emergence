from pathlib import Path
import numpy as np
for p in sorted(Path('../..').glob('round63[23]/*/*.dat')):
 seed=float(p.name.split('_')[2]);q=int(p.name.split('.')[-2])
 if '632' in str(p) and q:continue
 line=next(x for x in open('launch4.txt') if x.startswith('mixed '+str(q)+' ') and x.split()[3]=='0.05' and float(x.split()[4])==seed)
 pred=float(line.split('abs ')[1].split()[0])
 rate=complex(line.split('z ')[1].split()[0]).real
 t,w,a=np.loadtxt(p).T
 m=(t>=50000)&(t<=250000)
 h,d=np.polyfit(t[m],np.log(a[m]),1)
 print(p,'N',m.sum(),'rate predicted/observed',rate,h,'coefficient predicted/observed',pred,np.exp(d),'ratio',np.exp(d)/pred)
