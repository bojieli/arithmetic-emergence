from weak import *
from pathlib import Path
V=make(1)[1].reshape(5,25,5,25)
M=np.fft.ifft(V[0],axis=1)*5
for q in [0,1,2]:
 C=M[:,q]
 print(q,np.count_nonzero(abs(C)>1e-10),np.linalg.norm(C-C.conj().T))
np.stack([M.real,M.imag]).astype('d').tofile('C.bin')
