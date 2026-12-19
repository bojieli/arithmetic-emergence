import numpy as np
k=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
H=[(np.diag(4-2*np.cos(2*np.pi*r*k/5))-U-U.T)/8 for r in range(3)]
e,Y=np.linalg.eigh(H[1]);m=np.sqrt(e[0]);v=Y[:,0]*np.sign(Y[0,0])
print(m,v)
F0=-2*m*m*v*v-H[0]@(v*v)
F2=-m*m*v*v-H[2]@(v*v)/2
A=H[2]-4*m*m*np.eye(5)
print(np.linalg.eigvalsh(A))
Y0=np.linalg.pinv(H[0])@F0;Y2=np.linalg.solve(A,F2)
print(Y0,Y2)
print('max corr')
for R in [16,20,28,40]:
 p=np.fromfile(f'profile{R}.bin')
 eta=np.sqrt(5/(2*m))*p[9]
 print(R,eta**2*Y0,2*eta**2*Y2)
