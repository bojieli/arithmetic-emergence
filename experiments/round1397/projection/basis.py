import numpy as np
p=np.loadtxt('carriers.txt').reshape(8,4,5,25)[3]
q=(p-p.mean(axis=1,keepdims=True)).reshape(4,125)
_,s,v=np.linalg.svd(q,full_matrices=False)
assert s.min()>1 and abs(v@v.T-np.eye(4)).max()<1e-12
assert abs(v.reshape(4,5,25).mean(axis=1)).max()<1e-12 and abs(q@v.T@v-q).max()<1e-12
np.savetxt('basis.txt',v,fmt='%.17g')
print(s)
