import numpy as np
f=np.load('/tmp/r678.npz')
Z=f['Z']
E,O,G,D,B,P=Z.T
r=E-44*D
print(np.percentile(r,[0,.1,1,50,99,99.9,100]))
for t in [.35,.45,.55,.65,.75,.85]:
    i=np.where((E>=t-.05)&(E<=t+.05))[0]
    for h in [np.argmin,np.argmax]:
        j=i[h(r[i])];print(j,Z[j])
