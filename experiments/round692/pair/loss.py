import numpy as np
from pathlib import Path
k=float(Path('power.txt').read_text().splitlines()[0].split()[-1])
for tag in ['bpair','equalpair','spair','bsel','buni']:
 d=np.loadtxt('../../round669/rotation/'+tag+'_1e-05_.05.txt')
 a=d[1:].reshape(100,200,-1)
 V=a[:,:,10].var(axis=1)
 E=a[:,:,7].mean(axis=1)
 print(tag)
 for start,end in [(40,70),(40,60),(50,70),(60,80),(70,90),(40,99)]:
    pred=k*(V[start:end].sum()+.5*(V[end]-V[start]))*1.e5
    obs=E[start]-E[end]
    print(start,end,*['%.7g'%z for z in [4*np.pi*pred,4*np.pi*obs,pred/obs]])
