from pathlib import Path
import numpy as np
data=[]
for m in range(4,32):
 for line in Path(f'period{m}.log').read_text().splitlines():
    if len(line.split())!=10:continue
    data.append([float(i) for i in line.replace('True','1').replace('False','0').split()])
z=np.array(data)
print('rows',len(z))
print('dt A time cases peak clean noisy shuffledFalsePositive maxSymmetryError')
for dt in [.03125,.015625]:
 for a in [.2,1.]:
    for t in [1,4,8,16,32,64]:
        w=z[(z[:,3]==dt)&(z[:,2]==a)&(z[:,4]==t)]
        if len(w)!=152:continue
        print(dt,a,t,len(w),int(w[:,5].sum()),*(w[:,6:8]==w[:,:1]).sum(0),sum(w[:,8]!=0),w[:,9].max())
