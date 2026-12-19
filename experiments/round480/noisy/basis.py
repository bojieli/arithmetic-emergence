import sys,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round469/local'))
from jets import B,coeff,g,nb
M=np.stack([a for t,a in coeff.items() if len(t)<=1])
U=np.linalg.svd(M,full_matrices=True)[2][7:].T
assert np.max(abs(M@U))<1e-11
names=np.unique([j for t in coeff for j in t])
terms=[];C=[]
for t,a in coeff.items():
    if len(t)<2: continue
    i=np.searchsorted(names,t).tolist()
    terms.append(i+[len(names)]*(3-len(i)))
    C.append(a@U)
print(len(terms),len(names))
np.savez('basis.npz',terms=np.array(terms,np.int32),S=np.ascontiguousarray(g[:,names],np.int32),C=np.array(C),U=U,nb=np.ascontiguousarray(nb,np.int32))
