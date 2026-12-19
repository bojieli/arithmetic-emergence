from pathlib import Path
import numpy as np
for f in sorted([*Path('../../round640/full').glob('*_1e-05_.05.txt'),*Path('../../round643/strong').glob('*_.05.txt')]):
 a=np.loadtxt(f); t,x,y,e=a[:,[0,1,2,6]].T
 b=(t>=5000)&(t<=20000)
 baseline=np.median(x[b]); E=e/np.median(e[b]);rho=x/y
 def start(q):return int(t[q][0]) if q.any() else '-'
 xx=x[:len(x)//40*40].reshape(-1,40)
 print(f.name,'end',int(t[-1]),'x0',x[0],'xbase',baseline,'maxGain',round(x.max()/x[0],3),'tpeak',t[x.argmax()],'fraction',round(max(rho),5),'firstE1,E10,X2,X5',start(E<.99),start(E<.9),start(x>2*baseline),start(x>5*baseline),'med2',next((i*20000 for i,z in enumerate(xx) if np.median(z)>2*baseline),'-'))
 if f.name.startswith('mixed'):
  for u in (800000,950000,1100000,1400000,1800000,2100000,3100000,3950000):
   if u>max(t):continue
   c=abs(t-u)<=25000
   print(u,'median gain, E',round(np.median(x[c])/x[0],4),round(np.median(E[c]),6))
