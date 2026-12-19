import numpy as np
s=open('disorder.py').read()
exec(s[s.index('i,j,z=np'):s.index('def launch')])
for k in range(5):
    U=np.repeat(np.eye(25),5,axis=0)*np.exp(2j*np.pi*k*z/5)[:,None]/np.sqrt(5)
    m=np.sqrt(np.maximum(0,np.linalg.eigvalsh(U.conj().T@M@U/8)))
    print(k,np.unique(np.round(m,7),return_counts=True))
