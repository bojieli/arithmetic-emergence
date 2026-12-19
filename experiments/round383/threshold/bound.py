from pathlib import Path
import numpy as np
n=108
l=4*np.sin(np.pi*np.arange(n)/n)**2
G=l[:,None,None]+l[None,:,None]+l[None,None,:]
G[0,0,0]=np.inf
D=np.mean(1/G)
print('periodic inverse diagonal',D)
for p in sorted(Path('data').glob('*.dat')):
 d=np.loadtxt(p)
 assert d.shape==(421,82)
 # Compare a site to its class mean and a fixed exterior site.
 # Fixed exterior anchors exist with |S|<1. Verify analytic tail estimate separately.
 L=d[:,31]/d[:,1]
 U=2+2*np.sqrt(D*np.max(d[:,11])/.02)
 i=L.argmax()
 if L[i]>U:
    print(p.stem,'max A/F',L[i],'at',i,'upper u',U,'min |1+S| <=',1/L[i],'center |1+S|',abs(d[i,16]+1),'first forced',np.flatnonzero(L>U)[0])
