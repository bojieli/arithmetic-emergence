from pathlib import Path
import numpy as np
with open('native.bin','rb') as f:
 M=np.fromfile(f,'d',15625).reshape(125,125)
 A,m=np.fromfile(f,'d',2)
 F=np.fromfile(f,'d',750).reshape(6,125)
i=np.arange(125)
E=np.eye(25)[i//5]*np.exp(2j*np.pi*(i[:,None]%5)/5)/np.sqrt(5)
Z=np.linalg.qr(E.conj().T@F[4:].T,mode='complete')[0][:,2:]
P=E@Z
for seed in [10981,10982]:
 g=np.random.default_rng(seed)
 U,R=np.linalg.qr(g.normal(size=(23,23))+1j*g.normal(size=(23,23)))
 U*=np.sign(np.diag(R).real)
 Q=np.eye(125)+2*(P@(U-np.eye(23))@P.conj().T).real
 K=Q@M@Q.T
 assert np.max(abs(F@Q.T-F))<1e-13
 assert np.max(abs(Q@Q.T-np.eye(125)))<1e-13
 assert np.max(abs(K.sum(0)))<1e-13
 assert np.max(abs(np.linalg.eigvalsh(M)-np.linalg.eigvalsh(K)))<1.e-13
 print(seed,'FQ err, force2 error, K-M, diag spread',np.max(abs(F@Q.T-F)),np.linalg.norm((K-M)@(F[0]**2)),abs(K-M).max(),np.ptp(K.diagonal()))
 with open(f'{seed}.bin','wb') as f:
  for a in [K,np.array([A,m]),F]:a.tofile(f)
plan=Path('plan').read_text().splitlines()
for bit in [1,-1]:
 Path(f'pair{bit}').write_text(''.join(t+'\n' for t in plan if int(t.split()[2])==bit and tuple(t.split()[:2]) in [('peak','3'),('rms','4'),('fine','3'),('rmsfine','4')]))
